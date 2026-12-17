from pathlib import Path
p = Path('public/openapi.yaml')
text = p.read_text(encoding='utf-8')
idx = text.find('\ncomponents:')
if idx == -1:
    raise SystemExit('components not found')
head = text[:text.find('\npaths:')]
tail = text[idx:]
new = head + r"""
paths:
  /health:
    get:
      summary: Health check
      description: Returns relay status, available providers, and runtime info.
      operationId: getHealth
      responses:
        '200':
          description: Relay is healthy
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/HealthResponse'

  /openapi.json:
    get:
      summary: OpenAPI spec pointer
      description: Returns a JSON pointer to the OpenAPI spec.
      operationId: getOpenApiPointer
      responses:
        '200':
          description: Pointer response
          content:
            application/json:
              schema:
                type: object
                properties:
                  message:
                    type: string

  /api/presenter/tts:
    post:
      summary: Presenter web SDK Gemini TTS contract
      description: |
        Backend contract used by the web PresenterTTS Gemini path.
        Accepts text and a Gemini prebuilt voice name, calls Gemini TTS server side,
        and returns base64 audio (or audio URL) for browser playback.
      operationId: presenterTts
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PresenterTTSRequest'
      responses:
        '200':
          description: Audio generated
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PresenterTTSResponse'
        '400':
          description: Invalid request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '502':
          description: Upstream Gemini TTS failure
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '503':
          description: Gemini key not configured
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /api/v1/tts/edge:
    post:
      summary: Edge TTS synthesis
      description: Synthesizes speech using the Edge Neural TTS relay path. Returns MP3 audio binary.
      operationId: synthesizeEdgeTTS
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/EdgeTTSRequest'
      responses:
        '200':
          description: Audio synthesized successfully
          content:
            audio/mpeg:
              schema:
                type: string
                format: binary
        '400':
          description: Invalid request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Synthesis failed
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /api/v1/tts/formatted:
    post:
      summary: Formatted TTS synthesis
      description: Synthesizes speech and returns the requested output format when supported by the relay runtime.
      operationId: synthesizeFormattedTTS
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/FormattedTTSRequest'
      responses:
        '200':
          description: Audio synthesized successfully
          content:
            application/octet-stream:
              schema:
                type: string
                format: binary
        '400':
          description: Invalid request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '422':
          description: Format/provider unavailable
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '503':
          description: Transcoder unavailable
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /api/v1/tts/gemini:
    post:
      summary: Gemini TTS proxy
      description: Server-side Gemini TTS/proxy route exposed by the relay.
      operationId: synthesizeGeminiTTS
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/GeminiTTSRequest'
      responses:
        '200':
          description: Gemini result
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GeminiTTSResponse'
        '400':
          description: Invalid request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '502':
          description: Upstream provider failed
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /api/v1/tts/batch:
    post:
      summary: Batch TTS pre-generation (CI/CD)
      description: Synthesizes multiple texts in batch and returns metadata for each item.
      operationId: batchSynthesize
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BatchTTSRequest'
      responses:
        '200':
          description: Batch results
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/BatchTTSResponse'
""" + tail
p.write_text(new, encoding='utf-8')
print('ok')
