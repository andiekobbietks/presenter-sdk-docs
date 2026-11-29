(() => {
  const select = document.querySelector('#preview-voice');
  const status = document.querySelector('#preview-status');
  if (!select || !status) {
    return;
  }

  const refresh = () => {
    if (!('speechSynthesis' in window)) {
      status.textContent = 'This browser does not expose speechSynthesis.';
      select.replaceChildren(new Option('Browser speech unavailable', ''));
      return;
    }
    const voices = window.speechSynthesis.getVoices();
    select.replaceChildren(...voices.map((voice) =>
      new Option(voice.name + ' — ' + voice.lang, voice.voiceURI)
    ));
    status.textContent = voices.length
      ? voices.length + ' browser voices available. Availability depends on this device and installed speech packs.'
      : 'No voices returned yet. Try Refresh voices.';
  };

  document.querySelector('#preview-refresh')?.addEventListener('click', refresh);
  window.speechSynthesis?.addEventListener('voiceschanged', refresh);
  document.querySelector('#preview-speak')?.addEventListener('click', () => {
    if (!('speechSynthesis' in window)) {
      return;
    }
    const voice = window.speechSynthesis.getVoices().find((item) => item.voiceURI === select.value);
    const utterance = new SpeechSynthesisUtterance(document.querySelector('#preview-text')?.value || '');
    if (voice) {
      utterance.voice = voice;
      utterance.lang = voice.lang;
    }
    utterance.onstart = () => { status.textContent = 'Speaking with the selected browser voice.'; };
    utterance.onend = () => { status.textContent = 'Playback complete.'; };
    utterance.onerror = (event) => { status.textContent = 'Speech error: ' + event.error; };
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utterance);
  });
  document.querySelector('#preview-stop')?.addEventListener('click', () => {
    window.speechSynthesis?.cancel();
    status.textContent = 'Playback stopped.';
  });
  refresh();
})();
