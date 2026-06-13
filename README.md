# AI-Kokoro-TTS
    Run text-to-speech locally using kokoro library

### GITHUB
    https://github.com/hexgrad/kokoro/blob/main/kokoro/pipeline.py

### EXAMPLES
    https://github.com/hexgrad/kokoro/tree/main/examples
    https://github.com/hexgrad/kokoro/blob/main/kokoro.js/README.md
 
## KPipeline is a language-aware support class with 2 main responsibilities:

    1. Perform language-specific G2P, mapping (and chunking) text -> phonemes
    2. Manage and store voices, lazily downloaded from HF if needed

    You are expected to have one KPipeline per language. If you have multiple
    KPipelines, you should reuse one KModel instance across all of them.

    KPipeline is designed to work with a KModel, but this is not required.
    There are 2 ways to pass an existing model into a pipeline:
    1. On init: us_pipeline = KPipeline(lang_code='a', model=model)
    2. On call: us_pipeline(text, voice, model=model)

    By default, KPipeline will automatically initialize its own KModel. To
    suppress this, construct a "quiet" KPipeline with model=False.

    A "quiet" KPipeline yields (graphemes, phonemes, None) without generating
    any audio. You can use this to phonemize and chunk your text in advance.

    A "loud" KPipeline _with_ a model yields (graphemes, phonemes, audio).

## Initialize a KPipeline.
        
    Args:
         lang_code: Language code for G2P processing
         model: KModel instance, True to create new model, False for no model
         trf: Whether to use transformer-based G2P
         device: Override default device selection ('cuda' or 'cpu', or None for auto)
                If None, will auto-select cuda if available
                If 'cuda' and not available, will explicitly raise an error

    def __init__(
        self,
        lang_code: str,
        repo_id: Optional[str] = None,
        model: Union[KModel, bool] = True,
        trf: bool = False,
        en_callable: Optional[Callable[[str], str]] = None,
        device: Optional[str] = None
    )

ALIASES = {
     'en-us': 'a',
     'en-gb': 'b',
     'es': 'e',
     'fr-fr': 'f',
     'hi': 'h',
     'it': 'i',
     'pt-br': 'p',
     'ja': 'j',
     'zh': 'z',
}

 LANG_CODES = dict(
     # pip install misaki[en]
     a='American English',
     b='British English',
     # espeak-ng
     e='es',
     f='fr-fr',
     h='hi',
     i='it',
     p='pt-br',

    # pip install misaki[ja]
     j='Japanese',

    # pip install misaki[zh]
     z='Mandarin Chinese',
 )

## Generate audio from either raw phonemes or pre-processed tokens.
        
    Args:
        tokens: Either a phoneme string or list of pre-processed MTokens
        voice: The voice to use for synthesis
        speed: Speech speed modifier (default: 1)
        model: Optional KModel instance (uses pipeline's model if not provided)
        
    Yields:
        KPipeline.Result containing the input tokens and generated audio
            
    Raises:
        ValueError: If no voice is provided or token sequence exceeds model limits

    def generate_from_tokens(
        self,
        tokens: Union[str, List[en.MToken]],
        voice: str,
        speed: float = 1,
        model: Optional[KModel] = None
    )

## Voices/Samples

> [!TIP]
> You can find samples for each of the voices in the [model card](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX#samples) on Hugging Face.

### American English

| Name         | Traits | Target Quality | Training Duration | Overall Grade |
| ------------ | ------ | -------------- | ----------------- | ------------- |
| **af_heart** | 🚺❤️   |                |                   | **A**         |
| af_alloy     | 🚺     | B              | MM minutes        | C             |
| af_aoede     | 🚺     | B              | H hours           | C+            |
| af_bella     | 🚺🔥   | **A**          | **HH hours**      | **A-**        |
| af_jessica   | 🚺     | C              | MM minutes        | D             |
| af_kore      | 🚺     | B              | H hours           | C+            |
| af_nicole    | 🚺🎧   | B              | **HH hours**      | B-            |
| af_nova      | 🚺     | B              | MM minutes        | C             |
| af_river     | 🚺     | C              | MM minutes        | D             |
| af_sarah     | 🚺     | B              | H hours           | C+            |
| af_sky       | 🚺     | B              | _M minutes_ 🤏    | C-            |
| am_adam      | 🚹     | D              | H hours           | F+            |
| am_echo      | 🚹     | C              | MM minutes        | D             |
| am_eric      | 🚹     | C              | MM minutes        | D             |
| am_fenrir    | 🚹     | B              | H hours           | C+            |
| am_liam      | 🚹     | C              | MM minutes        | D             |
| am_michael   | 🚹     | B              | H hours           | C+            |
| am_onyx      | 🚹     | C              | MM minutes        | D             |
| am_puck      | 🚹     | B              | H hours           | C+            |
| am_santa     | 🚹     | C              | _M minutes_ 🤏    | D-            |

### British English

| Name        | Traits | Target Quality | Training Duration | Overall Grade |
| ----------- | ------ | -------------- | ----------------- | ------------- |
| bf_alice    | 🚺     | C              | MM minutes        | D             |
| bf_emma     | 🚺     | B              | **HH hours**      | B-            |
| bf_isabella | 🚺     | B              | MM minutes        | C             |
| bf_lily     | 🚺     | C              | MM minutes        | D             |
| bm_daniel   | 🚹     | C              | MM minutes        | D             |
| bm_fable    | 🚹     | B              | MM minutes        | C             |
| bm_george   | 🚹     | B              | MM minutes        | C             |
| bm_lewis    | 🚹     | C              | H hours           | D+            |