#!/usr/bin/env bash
cleanprompt() {
  export _OLD_PS1="$PS1"
  export _OLD_PROMPT_COMMAND="$PROMPT_COMMAND"
  unset PROMPT_COMMAND
  printf "\033]0;CIT275 Lab Capture\007"
  export PS1="\[\e[32m\]$\[\e[0m\] "
  clear
}
fullprompt() {
  [ -n "$_OLD_PS1" ] && export PS1="$_OLD_PS1"
  [ -n "$_OLD_PROMPT_COMMAND" ] && export PROMPT_COMMAND="$_OLD_PROMPT_COMMAND"
  clear
}
