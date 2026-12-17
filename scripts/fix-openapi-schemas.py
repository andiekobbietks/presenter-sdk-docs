from pathlib import Path
p = Path('public/openapi.yaml')
text = p.read_text(encoding='utf-8')

old = """  schemas:
    HealthResponse:"""
if old not in text:
    raise SystemExit('schema anchor not found')
new = r"""  schemas:
    PresenterTTSRequest:
      type: object
      required: [text]
      properties:
        text:
          type: string
          description: Text to synthesize.
        voiceName:
          type: string
          description: Gemini prebuilt voice name.
          example: Kore
        model:
          type: string
          description: Gemini TTS model id.
          example: gemini-3.8-flash-tts

    PresenterTTSResponse:
      type: object
      properties:
        audioBase64:
          type: string
          description: Base64-encoded audio bytes.
        audioUrl:
          type: string
          description: Optional audio URL.
        duration:
          type: number
        voiceName:
          type: string
        model:
          type: string
        wordBoundaries:
          type: array
          items:
            type: object
        sentenceBoundaries:
          type: array
          items:
            type: object

    EdgeTTSRequest:
      type: object
      required: [text]
      properties:
        text:
          type: string
        voiceId:
          type: string
          example: en-GB-SoniaNeural

    FormattedTTSRequest:
      type: object
      required: [text, format]
      properties:
        text:
          type: string
        voiceId:
          type: string
        format:
          type: string
          description: Requested audio format id.
        providerOrder:
          type: array
          items:
            type: string

    GeminiTTSRequest:
      type: object
      required: [text]
      properties:
        text:
          type: string
        voiceName:
          type: string
          example: Kore

    GeminiTTSResponse:
      type: object
      additionalProperties: true

    HealthResponse:"""
p.write_text(text.replace(old, new), encoding='utf-8')
print('ok')
