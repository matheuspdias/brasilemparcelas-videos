# Brasil em Parcelas — produção

- `tts_in/*.json`: pedidos de narração. O push dispara a Action `tts`, que gera cada fala pela API do HeyGen
  (segredo `HEYGEN_API_KEY`) em `media/<ep>/audio/NNN.mp3` e registra a duração em `episodes/<ep>/tts.tsv`.
