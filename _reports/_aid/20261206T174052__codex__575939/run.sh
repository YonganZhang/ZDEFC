#!/bin/bash
set -euo pipefail
source "$(dirname "$0")/meta.env"
SCRIPT_DIR="$(dirname "$REPORT_VALIDATOR")"
source "$SCRIPT_DIR/llm-tmux-lib.sh"
PROVIDER_FINISHED=0
cleanup_finished_worker() {
  # The waiter may have died. Never reclaim while the provider/heartbeat is live.
  [ "$PROVIDER_FINISHED" = 1 ] || return 0
  cleanup_isolated_homes
  [ "$PROVIDER" != gemini ] || python3 "$SCRIPT_DIR/aid.py" _inflight-job release "$JOB_ID" gemini >/dev/null 2>&1 || true
  [ -z "${INFLIGHT_LEASE_KEY:-}" ] || python3 "$SCRIPT_DIR/aid.py" _inflight-release "$INFLIGHT_LEASE_KEY" >/dev/null 2>&1 || true
  [ -z "${KIMI_LEASE_KEY:-}" ] || python3 "$SCRIPT_DIR/aid.py" _kimi-release "$KIMI_LEASE_KEY" >/dev/null 2>&1 || true
  [ -z "${ISOLATED_CODEX_HOME:-}" ] || python3 "$SCRIPT_DIR/aid.py" _cleanup-codex-home "$ISOLATED_CODEX_HOME" "$JOB_ID" >/dev/null 2>&1 || true
  [ -z "${DEEPSEEK_KEY_FILE:-}" ] || rm -f -- "$DEEPSEEK_KEY_FILE"
}
trap cleanup_finished_worker EXIT
if [ -f "$(dirname "$0")/.secret.env" ]; then
  source "$(dirname "$0")/.secret.env"
  rm -f -- "$(dirname "$0")/.secret.env"
fi
# Actual workers adopt a live reservation or re-admit atomically before dispatch.
# A killed launcher cannot leave a live worker charged to its dead PID.
if [ -n "$INFLIGHT_LEASE_KEY" ] || [ -n "$KIMI_LEASE_KEY" ]; then
  pending_key="${INFLIGHT_LEASE_KEY:-$KIMI_LEASE_KEY}"
  if ! python3 "$SCRIPT_DIR/aid.py" _inflight-adopt "$pending_key" "$$" "$JOB_ID" "$PROVIDER" "$GATE" 2>>"$PANE_LOG"; then
  if [ "$PROVIDER" = kimi ]; then
    python3 "$SCRIPT_DIR/aid.py" _kimi-release "$KIMI_LEASE_KEY" >/dev/null 2>&1 || true
    handoff="$(python3 "$SCRIPT_DIR/aid.py" _kimi-acquire "$KIMI_MODEL" "$FORCE_KIMI" "$GATE" "$$" "$ROUTE_TIER" "$MODEL_PINNED" "$NO_AUTO_TIER" "$REPORT_DIR" "$SCOPE" 2>>"$PANE_LOG")" || {
      PROVIDER_FINISHED=1; printf '1\n' > "$RC_FILE"; touch "$DONE_FILE"; exit 1;
    }
    IFS=$'\t' read -r KIMI_MODEL KIMI_LEASE_KEY <<< "$handoff"
  else
    python3 "$SCRIPT_DIR/aid.py" _inflight-release "$INFLIGHT_LEASE_KEY" >/dev/null 2>&1 || true
    request_model="$GEMINI_PRIMARY_MODEL"
    case "$PROVIDER" in codex) request_model="$CODEX_MODEL" ;; deepseek) request_model="$DEEPSEEK_MODEL" ;; esac
    handoff="$(python3 "$SCRIPT_DIR/aid.py" _inflight-acquire "$PROVIDER" "$ROUTE_TIER" "$request_model" "$MODEL_PINNED" "$REQUEST_EFFORT" "$SCOPE" "$NO_AUTO_TIER" "$FORCE_KIMI" "$$" "$JOB_ID" "$REPORT_DIR" 1 "$ISOLATED_CODEX_HOME" "$ROUTE_ACCOUNT_ID" 2>>"$PANE_LOG")" || {
      PROVIDER_FINISHED=1; printf '1\n' > "$RC_FILE"; touch "$DONE_FILE"; exit 1;
    }
    IFS=$'\t' read -r admitted_model INFLIGHT_LEASE_KEY ROUTE_SLOT admitted_effort ROUTE_ACCOUNT_ID <<< "$handoff"
    [ "$ROUTE_SLOT" != - ] || ROUTE_SLOT=""
    [ "$ROUTE_ACCOUNT_ID" != - ] || ROUTE_ACCOUNT_ID=""
    case "$PROVIDER" in
      gemini) GEMINI_PRIMARY_MODEL="$admitted_model" ;;
      codex) CODEX_MODEL="$admitted_model"; [ "$admitted_effort" = - ] || CODEX_EFFORT="$admitted_effort" ;;
      deepseek) DEEPSEEK_MODEL="$admitted_model"; [ "$admitted_effort" = - ] || DEEPSEEK_EFFORT="$admitted_effort" ;;
    esac
  fi
  fi
  python3 - "$(dirname "$0")/meta.env" "$INFLIGHT_LEASE_KEY" "$KIMI_LEASE_KEY" "$ROUTE_SLOT" "$ROUTE_ACCOUNT_ID" "$GEMINI_PRIMARY_MODEL" "$CODEX_MODEL" "$CODEX_EFFORT" "$DEEPSEEK_MODEL" "$DEEPSEEK_EFFORT" "$KIMI_MODEL" <<'PYHANDOFF'
import os,pathlib,shlex,sys,tempfile
path=pathlib.Path(sys.argv[1])
names=('INFLIGHT_LEASE_KEY','KIMI_LEASE_KEY','ROUTE_SLOT','ROUTE_ACCOUNT_ID','GEMINI_PRIMARY_MODEL','CODEX_MODEL','CODEX_EFFORT','DEEPSEEK_MODEL','DEEPSEEK_EFFORT','KIMI_MODEL')
values=dict(zip(names,sys.argv[2:]))
lines=[line for line in path.read_text().splitlines() if line.partition('=')[0] not in values]
lines += [name+'='+shlex.quote(value) for name,value in values.items()]
fd,temporary=tempfile.mkstemp(prefix='.worker-meta-',dir=path.parent)
with os.fdopen(fd,'w') as stream:stream.write('\n'.join(lines)+'\n')
os.replace(temporary,path)
PYHANDOFF
fi
touch "$(dirname "$0")/.worker-admitted"
if [ -f "$(dirname "$0")/.secret.env" ]; then
  source "$(dirname "$0")/.secret.env"
  rm -f -- "$(dirname "$0")/.secret.env"
fi

event() {
  local type="$1"; shift
  local message="$*"
  if [ ! -f "$EVENTS_FILE" ]; then
    printf "ts\telapsed_s\tprovider\ttype\tmessage\n" > "$EVENTS_FILE"
    chmod 600 "$EVENTS_FILE"
  fi
  local now elapsed
  now="$(date +%s)"
  elapsed=$(( now - START_EPOCH ))
  printf "%s\t%s\t%s\t%s\t%s\n" "$(date -Iseconds)" "$elapsed" "$PROVIDER" "$type" "$(printf '%s' "$message" | tr '\t\r\n' '   ')" >> "$EVENTS_FILE"
}

valid_report() {
  if [ "${MODE:-review}" = assist ]; then
    [ -s "$1" ] && [ ! -L "$1" ]
  else
    python3 "$REPORT_VALIDATOR" "$1" "$JOB_ID" "$PROVIDER"
  fi
}

write_status() {
  local state="$1" completion="$2" detail="${3:-}"
  local last_line progress_age pane_bytes now
  now="$(date +%s)"
  progress_age=$(( now - $(stat -c %Y "$PROGRESS_FILE" 2>/dev/null || echo "$now") ))
  pane_bytes="$(stat -c %s "$PANE_LOG" 2>/dev/null || echo 0)"
  if [ "$state" = "RUNNING" ] && [ "$progress_age" -gt "$REPORT_STALE_SEC" ]; then
    state="RUNNING_NO_REPORT"
    detail="$detail; progress.md stale for ${progress_age}s"
  fi
  last_line="$(tail -1 "$PANE_LOG" 2>/dev/null | head -c 240 || true)"
  cat > "$STATUS_FILE" <<EOF
# Foreign Aid Live Status

JOB_ID: $JOB_ID
PROVIDER: $PROVIDER
STATE: $state
COMPLETION_STATUS: $completion
DETAIL: $detail
UPDATED_AT: $(date -Iseconds)
TIMEOUT_SEC: $TIMEOUT_SEC
PROVIDER_ATTEMPTS_MAX: $PROVIDER_ATTEMPTS_MAX
TMUX_SESSION: $SESSION
REPORT_DIR: $REPORT_DIR
PROGRESS_AGE_SEC: $progress_age
PANE_BYTES: $pane_bytes
LAST_OUTPUT: $last_line

Attach:
\`\`\`bash
tmux attach -t $SESSION
\`\`\`
EOF
  chmod 600 "$STATUS_FILE"
}

run_provider() {
  local claude_route_args=(--tier "$ROUTE_TIER" --scope "$SCOPE" --model-pinned "$MODEL_PINNED" --guard-total-bytes "$GUARD_TOTAL_BYTES" --guard-total-lines "$GUARD_TOTAL_LINES")
  [ -z "$REQUEST_EFFORT" ] || claude_route_args+=(--effort "$REQUEST_EFFORT")
  [ "$NO_AUTO_TIER" != 1 ] || claude_route_args+=(--no-auto-tier)
  [ "$ALLOW_4_6" != 1 ] || claude_route_args+=(--allow-4-6)
  [ "$FORCE_OPUS" != 1 ] || claude_route_args+=(--force-opus)
  cd "$REPO"
  case "$PROVIDER" in
    kimi)
      timeout --kill-after=5s "$TIMEOUT_SEC" python3 "$SCRIPT_DIR/hy4-claude-runner.py" --model "$KIMI_MODEL" --prompt "Read the complete task instructions in $PROMPT_RUN and follow them."
      ;;
    deepseek)
      timeout --kill-after=5s "$TIMEOUT_SEC" python3 "$SCRIPT_DIR/deepseek-claude-runner.py" --model "$DEEPSEEK_MODEL" --prompt "Read the complete task instructions in $PROMPT_RUN and follow them."
      ;;
    codex)
      local permission_args=(--dangerously-bypass-approvals-and-sandbox)
      python3 "$SCRIPT_DIR/aid.py" _verify-codex-home "$ISOLATED_CODEX_HOME" "$JOB_ID" "$ROUTE_ACCOUNT_ID" || return 2
      if [ "$CODEX_AUTH_MODE" = chatgptAuthTokens ] || [ "$CODEX_AUTH_MODE" = chatgpt ]; then unset OPENAI_API_KEY CODEX_API_KEY CODEX_ACCESS_TOKEN; fi
      if [ -n "${LLM_CODEX_RESUME_THREAD:-}" ]; then
        CODEX_HOME="$ISOLATED_CODEX_HOME" timeout --kill-after=5s "$TIMEOUT_SEC" "$BIN_PATH" exec resume --json \
          -m "$CODEX_MODEL" -c model_reasoning_effort="\"$CODEX_EFFORT\"" \
          "${permission_args[@]}" \
          --skip-git-repo-check \
          "$LLM_CODEX_RESUME_THREAD" - < "$PROMPT_RUN"
      else
        CODEX_HOME="$ISOLATED_CODEX_HOME" timeout --kill-after=5s "$TIMEOUT_SEC" "$BIN_PATH" exec --json \
          -m "$CODEX_MODEL" -c model_reasoning_effort="\"$CODEX_EFFORT\"" \
          "${permission_args[@]}" \
          --skip-git-repo-check \
          - < "$PROMPT_RUN"
      fi
      ;;
    gemini)
      if [ "$GEMINI_CLAUDE_MODE" = 1 ]; then
        timeout --kill-after=5s "$TIMEOUT_SEC" python3 "$AGY_CLAUDE_ADAPTER" --runner --bin "$BIN_PATH" \
          "${claude_route_args[@]}" --model "$GEMINI_PRIMARY_MODEL" --prompt-file "$PROMPT_RUN" --report-dir "$REPORT_DIR" --permission-mode "$PERMISSION_MODE"
        return $?
      fi
      # Use the official cached OAuth login; inherited API keys must not change billing.
      unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_APPLICATION_CREDENTIALS GOOGLE_CLOUD_PROJECT
      unset OPENAI_API_KEY CODEX_API_KEY ANTHROPIC_API_KEY
      python3 - "$PROMPT_RUN" "$REPORT_DIR/prompt.ndjson" <<'PYINPUT'
import json, pathlib, sys
prompt = pathlib.Path(sys.argv[1]).read_text()
pathlib.Path(sys.argv[2]).write_text(json.dumps({"event": "user", "message": {"content": prompt}}) + "\n")
PYINPUT
      local models=("$GEMINI_PRIMARY_MODEL") fallback model safe_model attempt_log rc classification i
      IFS=',' read -r -a fallback <<< "$GEMINI_FALLBACK_MODELS"
      for model in "${fallback[@]}"; do
        [ -n "$model" ] && { models+=("$model"); break; }
      done

      python3 "$SCRIPT_DIR/aid.py" _gemini-work-baseline "$REPORT_DIR" || return 2
      for i in "${!models[@]}"; do
        model="${models[$i]}"
        safe_model="${model//[^A-Za-z0-9_.-]/_}"
        attempt_log="$REPORT_DIR/gemini-attempt-$((i + 1))-$safe_model.log"
        event "model_attempt" "model=$model attempt=$((i + 1))/${#models[@]}"
        echo "Gemini model attempt $((i + 1))/${#models[@]}: $model"

        set +e
        local permission_args=() model_args=()
        [ "$PERMISSION_MODE" != bypass ] || permission_args=(--dangerously-skip-permissions)
        [ -z "$model" ] || model_args=(--model "$model")
        PATH="$GEMINI_EXEC_PATH" \
          timeout --kill-after=5s "$TIMEOUT_SEC" python3 "$CLAUDE_POOL_ADAPTER" \
            --family gemini --slot "$ROUTE_SLOT" --account-id "$ROUTE_ACCOUNT_ID" --bin "$GEMINI_BIN_PATH" --model "$model" \
            --prompt-file "$PROMPT_RUN" --report-dir "$REPORT_DIR" --permission-mode "$PERMISSION_MODE" 2>&1 | tee -a "$attempt_log"
        rc=${PIPESTATUS[0]}
        set -e

        if [ "$rc" -eq 0 ]; then
          rm -f "$FINAL_CLASS_FILE"
          event "model_attempt_ok" "model=$model rc=0"
          return 0
        fi

        classification="UNKNOWN"
        if [ -x "$CLASSIFY_SCRIPT" ]; then
          set +e
          "$CLASSIFY_SCRIPT" "$attempt_log" gemini "$rc" > "$REPORT_DIR/gemini-attempt-$((i + 1))-classification.txt"
          set -e
          classification="$(awk -F= '/^classification=/{print $2; exit}' "$REPORT_DIR/gemini-attempt-$((i + 1))-classification.txt" 2>/dev/null || true)"
          [ -n "$classification" ] || classification="UNKNOWN"
          cp "$REPORT_DIR/gemini-attempt-$((i + 1))-classification.txt" "$FINAL_CLASS_FILE"
        fi
        event "model_attempt_fail" "model=$model rc=$rc classification=$classification"

        if [ "$classification" = "QUOTA_EXHAUSTED" ] && [ "$i" = 0 ] && [ "${#models[@]}" = 2 ] &&
           python3 "$SCRIPT_DIR/aid.py" _gemini-retry-safe "$REPORT_DIR" "$attempt_log"; then
          local retry_admission
          retry_admission="$(python3 "$SCRIPT_DIR/aid.py" _gemini-fallback-admit "$REPORT_DIR" "${models[1]}" "$ROUTE_TIER" "$SCOPE" "$NO_AUTO_TIER" "$$" "$JOB_ID")" || return 1
          IFS=$'\t' read -r GEMINI_PRIMARY_MODEL INFLIGHT_LEASE_KEY ROUTE_SLOT ROUTE_ACCOUNT_ID <<< "$retry_admission"
          [ "$ROUTE_SLOT" != - ] || ROUTE_SLOT=""
          [ "$ROUTE_ACCOUNT_ID" != - ] || ROUTE_ACCOUNT_ID=""
          models[1]="$GEMINI_PRIMARY_MODEL"
          echo "Quota exhausted for $model; falling back to ${models[1]}"
          event "model_fallback" "from=$model to=${models[1]} reason=QUOTA_EXHAUSTED fresh_admission=$INFLIGHT_LEASE_KEY"
          continue
        fi
        return "$rc"
      done
      return 1
      ;;
    claude)
      if [ "$CLAUDE_POOL_MODE" = 1 ]; then
        timeout --kill-after=5s "$TIMEOUT_SEC" python3 "$AGY_CLAUDE_ADAPTER" --runner --bin "$BIN_PATH" \
          "${claude_route_args[@]}" --model "$CLAUDE_MODEL" --prompt-file "$PROMPT_RUN" --report-dir "$REPORT_DIR" --permission-mode "$PERMISSION_MODE"
        return $?
      fi
      # Follow the caller's installed CLI; keep explicit executable overrides.
      CLAUDE_BIN="$BIN_PATH"
      if [[ "$(readlink -f "$CLAUDE_BIN" 2>/dev/null || printf '%s' "$CLAUDE_BIN")" == *"claude-clean"* ]]; then
        echo "blocked: resolved claude binary is claude-clean: $CLAUDE_BIN" >&2
        return 64
      fi
      local permission_args=()
      [ "$PERMISSION_MODE" != bypass ] || permission_args=(--dangerously-skip-permissions)
      timeout --kill-after=5s "$TIMEOUT_SEC" "$CLAUDE_BIN" --print \
        --model "$CLAUDE_MODEL" --effort "$CLAUDE_EFFORT" \
        "${permission_args[@]}" \
        --verbose \
        --output-format=stream-json \
        --include-partial-messages \
        --no-session-persistence < "$PROMPT_RUN"
      ;;
  esac
}

write_status "RUNNING" "IN_PROGRESS" "tmux worker started"
case "$PROVIDER" in
  kimi) event "model_start" "provider=$PROVIDER model=$KIMI_MODEL" ;;
  deepseek) event "model_start" "provider=$PROVIDER model=$DEEPSEEK_MODEL effort=$DEEPSEEK_EFFORT" ;;
  codex) event "model_start" "provider=$PROVIDER model=$CODEX_MODEL effort=$CODEX_EFFORT" ;;
  claude) event "model_start" "provider=$PROVIDER model=$CLAUDE_MODEL" ;;
  gemini) event "model_start" "provider=$PROVIDER model=$GEMINI_PRIMARY_MODEL" ;;
  *) event "model_start" "provider=$PROVIDER" ;;
esac
(
  while true; do
    sleep "$HEARTBEAT_SEC"
    if [ "$PROVIDER" = gemini ]; then
      python3 "$SCRIPT_DIR/aid.py" _inflight-job renew "$JOB_ID" gemini "$$" >/dev/null 2>&1 || true
    else
      [ -z "${INFLIGHT_LEASE_KEY:-}" ] || python3 "$SCRIPT_DIR/aid.py" _inflight-renew "$INFLIGHT_LEASE_KEY" >/dev/null 2>&1 || true
    fi
    [ -z "${KIMI_LEASE_KEY:-}" ] || python3 "$(dirname "$REPORT_VALIDATOR")/aid.py" _inflight-renew "$KIMI_LEASE_KEY" >/dev/null 2>&1 || true
    write_status "RUNNING" "IN_PROGRESS" "heartbeat; provider process still active or session still open"
    event "heartbeat" "tmux session active progress_age=$(($(date +%s) - $(stat -c %Y "$PROGRESS_FILE" 2>/dev/null || date +%s))) pane_bytes=$(stat -c %s "$PANE_LOG" 2>/dev/null || echo 0)"
  done
) &
HB_PID=$!

set +e
run_provider 2>&1 | tee -a "$PANE_LOG"
RC=${PIPESTATUS[0]}
set -e
CODEX_JSON_STATE=legacy
if [ "$PROVIDER" = codex ]; then
  CODEX_JSON_STATE="$(python3 "$SCRIPT_DIR/aid.py" _codex-result "$PANE_LOG" "$PROMPT_RUN" "$RESULT_FILE" "$MODE" "$RC")" || CODEX_JSON_STATE=invalid
  if { [ "$CODEX_JSON_STATE" = failed ] || [ "$CODEX_JSON_STATE" = invalid ]; } && [ "$RC" -eq 0 ]; then RC=1; fi
fi
if [ "$PROVIDER" = codex ] && { [ "$RC" -ne 0 ] || ! valid_report "$RESULT_FILE"; }; then
  python3 "$SCRIPT_DIR/aid.py" _codex-diagnostics "$PANE_LOG" "$PROMPT_RUN" "$REPORT_DIR/codex-diagnostics.log"
  if [ "$RC" -eq 124 ] || [ "$RC" -eq 137 ]; then
    printf 'classification=TIMEOUT\nprovider=codex\nreason=Codex execution timeout\n' > "$FINAL_CLASS_FILE"
  elif [ "$CODEX_JSON_STATE" = invalid ]; then
    printf 'classification=TOOLING\nprovider=codex\nreason=Malformed or incomplete native JSON terminal stream\n' > "$FINAL_CLASS_FILE"
  else
    bash "$CLASSIFY_SCRIPT" "$REPORT_DIR/codex-diagnostics.log" codex "$RC" > "$FINAL_CLASS_FILE" || true
  fi
  if grep -q '^classification=AUTH$' "$FINAL_CLASS_FILE"; then
    printf 'suggestion=Refresh the canonical Codex login, then retry this task; no rotating refresh token is available inside the job.\n' >> "$FINAL_CLASS_FILE"
    echo 'Codex task access token was rejected. Refresh the canonical login before retrying; this job has no canonical rotating refresh credential.' >> "$PANE_LOG"
  fi
fi

kill "$HB_PID" >/dev/null 2>&1 || true
wait "$HB_PID" 2>/dev/null || true
PROVIDER_FINISHED=1
cleanup_finished_worker
printf '%s\n' "$RC" > "$RC_FILE"
event "model_end" "rc=$RC"
touch "$DONE_FILE"

if [ "$RC" -eq 0 ] && valid_report "$RESULT_FILE"; then
  write_status "COMPLETE" "COMPLETE" "completion marker confirmed"
  event "complete_marker_found" "result.md complete"
  exit 0
fi
# A worker that stops to ask a question is not a failure: keep its report as written.
if python3 "$REPORT_VALIDATOR" "$RESULT_FILE" "$JOB_ID" "$PROVIDER" BLOCKED; then
  write_status "BLOCKED" "BLOCKED" "worker needs a decision; see Errors Or Blockers in result.md"
  event "blocked_report_found" "result.md blocked"
  exit 0
fi

write_status "INCOMPLETE" "INCOMPLETE" "provider exited rc=$RC without a valid COMPLETE report; retained for ${FAILED_SESSION_TTL_SEC}s"
event "missing_complete_marker" "provider exited rc=$RC; tmux retained for ${FAILED_SESSION_TTL_SEC}s"
{
  echo ""
  echo "=== COMPLETION MARKER MISSING ==="
  echo "result.md does not satisfy the strict COMPLETE report contract"
  echo "This tmux session is retained for ${FAILED_SESSION_TTL_SEC}s for inspection."
  echo "Report directory: $REPORT_DIR"
} | tee -a "$PANE_LOG"

sleep "$FAILED_SESSION_TTL_SEC"
event "retention_expired" "closing incomplete tmux session after ${FAILED_SESSION_TTL_SEC}s"
exit 0
