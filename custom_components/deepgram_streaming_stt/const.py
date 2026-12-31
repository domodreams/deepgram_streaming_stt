"""Constants of Deepgram Streaming STT.

The language lists come from ha-deepgram-stt, see NOTICE.
"""

DOMAIN = "deepgram_streaming_stt"
OTHER_DOMAIN = "deepgram_stt"  # the integration whose key can be reused
NAME = "Deepgram Streaming STT"

CONF_MODEL = "model"
CONF_NUMERALS = "numerals"
CONF_PUNCTUATE = "punctuate"
CONF_SMART_FORMAT = "smart_format"
# Commands, not prose: with either of the first two on, a pause becomes a full stop
# ("soggiorno. A 21 gradi") and Home Assistant no longer recognizes the sentence.
DEFAULT_FORMAT = {CONF_SMART_FORMAT: False, CONF_PUNCTUATE: False, CONF_NUMERALS: True}

MODEL_NOVA2 = "nova-2"
MODEL_NOVA3 = "nova-3"
MODELS = (MODEL_NOVA3, MODEL_NOVA2)
DEFAULT_MODEL = MODEL_NOVA3

NOVA3_LANGUAGES = (
    "af", "ar", "as", "be", "bn", "bs", "bg", "ca", "zh", "hr", "cs", "da", "nl", "en",
    "et", "fi", "fr", "de", "el", "gl", "gu", "he", "hi", "hu", "hy", "id", "it", "ja",
    "ka", "kk", "kn", "ko", "lv", "lt", "mk", "mn", "mr", "ms", "ne", "no", "fa", "pa",
    "pl", "ps", "pt", "ro", "ru", "sr", "sk", "sl", "es", "sv", "tl", "ta", "te", "th",
    "tr", "uk", "ur", "vi", "xh", "zu",
)

NOVA2_LANGUAGES = (
    "bg", "ca", "zh", "hr", "cs", "da", "nl", "en", "et", "fi", "fr", "de", "el", "hi",
    "hu", "id", "it", "ja", "ko", "lv", "lt", "ms", "no", "pl", "pt", "ro", "ru", "sk",
    "es", "sv", "th", "tr", "uk", "vi",
)

SUPPORTED_LANGUAGES = {
    MODEL_NOVA3: NOVA3_LANGUAGES,
    MODEL_NOVA2: NOVA2_LANGUAGES,
}
