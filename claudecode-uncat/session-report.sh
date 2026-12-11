#!/bin/zsh
# Reports elapsed time and token usage for the latest Claude Code session in this folder.
f=$(ls -t ~/.claude/projects/-Users-rg0445oo-Desktop-Fr-ai-day-benches/*.jsonl | head -1)
jq -rs '
  [ .[] | select(.timestamp) ] as $all
  | ($all | map(.timestamp | sub("\\.[0-9]+Z$";"Z") | fromdateiso8601)) as $t
  | [ .[] | select(.type=="assistant" and .message.usage) ] | unique_by(.message.id) as $a
  | {
      start: ($t|min|todate), end: ($t|max|todate),
      elapsed_min: ((($t|max)-($t|min))/60*10|floor/10),
      assistant_turns: ($a|length),
      input_tokens: ($a|map(.message.usage.input_tokens//0)|add),
      output_tokens: ($a|map(.message.usage.output_tokens//0)|add),
      cache_write_tokens: ($a|map(.message.usage.cache_creation_input_tokens//0)|add),
      cache_read_tokens: ($a|map(.message.usage.cache_read_input_tokens//0)|add)
    }
  | . + {total_tokens: (.input_tokens+.output_tokens+.cache_write_tokens+.cache_read_tokens)}
' "$f"
