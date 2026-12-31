# Deepgram Streaming STT for Home Assistant

[![Validate](https://github.com/domodreams/deepgram_streaming_stt/actions/workflows/validate.yml/badge.svg)](https://github.com/domodreams/deepgram_streaming_stt/actions/workflows/validate.yml)
[![HACS custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz)

Speech-to-text for Home Assistant Assist with [Deepgram](https://deepgram.com). The audio is sent to
Deepgram while you speak, not uploaded at the end, so the text is ready shortly after your last word.

In our test, with six short Italian commands in a synthetic voice, repeated three times:

| From the end of the audio to the text | Median | Slowest |
|---|---|---|
| Recording uploaded at the end | 1.5 s | 5.0 s |
| This integration | 0.2 s | 0.3 s |

Your figures depend on your connection.

## Requirements

- Home Assistant 2025.8 or later
- A [Deepgram API key](https://console.deepgram.com). Deepgram charges for use according to its own
  price list.

## Installation

### HACS

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=domodreams&repository=deepgram_streaming_stt&category=integration)

1. Use the button above. Or, in HACS, open the menu at the top right, choose *Custom repositories*,
   and add `https://github.com/domodreams/deepgram_streaming_stt` with type *Integration*.
2. Download *Deepgram Streaming STT* and restart Home Assistant.

### Manual

Copy `custom_components/deepgram_streaming_stt` to `/config/custom_components/` and restart
Home Assistant.

## Setup

1. *Settings > Devices & services > Add integration > Deepgram Streaming STT*, then enter the API key.
   If [ha-deepgram-stt](https://github.com/devqcf/ha-deepgram-stt) is already set up, you can leave the
   key empty: the one it uses at that moment is copied.
2. *Settings > Voice assistants*, open your assistant and choose *Deepgram Streaming* as
   speech-to-text. If it is not in the list, check that the language of the assistant is one the
   chosen model supports.

## Options

| Option | Default | Notes |
|---|---|---|
| Model | Nova-3 | Nova-3 or Nova-2 |
| Smart formatting | off | Turns a pause into a full stop |
| Punctuation | off | Turns a pause into a full stop |
| Numbers as digits | on | "twenty one" becomes "21" |

With a full stop in the middle ("living room. To 21 degrees") Home Assistant may not recognize the
command. This is why the first two are off. Turn them on if your conversation agent copes with
punctuation, as language models do.

## How it behaves

- Home Assistant decides when you have finished speaking, not this integration. If a command is cut
  at a pause, or listening goes on because of a television, changing the speech-to-text engine does
  not help.
- The text is made of all the final pieces Deepgram sends.
- If the live connection fails, the same audio is sent again as a recording.
- If Deepgram rejects the key, Home Assistant asks for a new one.

## Privacy

What you say to Assist is sent to Deepgram, in the cloud. This integration does not save the audio and
never logs the text or the key.

## Troubleshooting

The entity shows the figures of the last command, empty if it failed:

| Attribute | Meaning |
|---|---|
| `last_path` | `streaming`, or `fallback` if the recording was sent |
| `last_connect_ms` | Time to open the connection, empty if it never opened |
| `last_finish_ms` | From the end of the audio to the text |
| `last_audio_s` | Length of the audio |

For one log line per command, add this to `configuration.yaml`:

```yaml
logger:
  logs:
    custom_components.deepgram_streaming_stt: debug
```

Problems and requests: [issues](https://github.com/domodreams/deepgram_streaming_stt/issues).

## Credits and licence

MIT, see [LICENSE](https://github.com/domodreams/deepgram_streaming_stt/blob/main/LICENSE). The language
lists, the shape of the config flow and some strings are adapted from
[ha-deepgram-stt](https://github.com/devqcf/ha-deepgram-stt) by devqcf, also MIT: see
[NOTICE](https://github.com/domodreams/deepgram_streaming_stt/blob/main/custom_components/deepgram_streaming_stt/NOTICE).

This project is not affiliated with Deepgram.
