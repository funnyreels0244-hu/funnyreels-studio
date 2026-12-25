#!/usr/bin/env bash
# mix2 with the beat really there (Dec 25): our bed sat about 24 dB under the voice, so 11-15% of a video was near silence; the channels that win have 1-3%.
# Between lines the bed now sits about 15 dB under the voice, and still ducks while somebody talks.
export MIX_MUS=${MIX_MUS:-9} MIX_REL=${MIX_REL:-160}; exec bash "$(dirname "$0")/mix2.sh" "$@"
