import { test, expect } from '@playwright/test';

test('speech preview loads voices and exposes accessible playback controls', async ({ page }) => {
  await page.addInitScript(() => {
    const state = { spoken: [], cancelled: 0, voices: [
      { name: 'Test Swahili Voice', lang: 'sw-KE', voiceURI: 'test-sw' },
      { name: 'Test Nigerian English', lang: 'en-NG', voiceURI: 'test-en-ng' },
    ] };
    class MockUtterance {
      constructor(text) { this.text = text; }
    }
    const mock = {
      getVoices: () => state.voices,
      speak: (utterance) => {
        state.spoken.push({ text: utterance.text, voice: utterance.voice?.voiceURI || null });
        utterance.onstart?.();
        utterance.onend?.();
      },
      cancel: () => { state.cancelled += 1; },
      addEventListener: () => {},
    };
    Object.defineProperty(window, 'speechSynthesis', { configurable: true, value: mock });
    window.SpeechSynthesisUtterance = MockUtterance;
    window.__speechPreviewTestState = state;
  });

  await page.goto('/productTsPresenterSdk/playground-tts/');
  await expect(page.getByRole('heading', { name: 'Speech preview' })).toBeVisible();
  const voiceSelect = page.locator('#preview-voice');
  await expect(voiceSelect.locator('option')).toHaveCount(2);
  await voiceSelect.selectOption('test-sw');
  await page.locator('#preview-text').fill('Akwaaba. Jambo.');
  await page.getByRole('button', { name: 'Speak' }).click();
  await expect(page.locator('#preview-status')).toContainText('Playback complete.');
  const spoken = await page.evaluate(() => window.__speechPreviewTestState.spoken);
  expect(spoken).toEqual([{ text: 'Akwaaba. Jambo.', voice: 'test-sw' }]);
  await page.getByRole('button', { name: 'Stop' }).click();
  await expect(page.locator('#preview-status')).toContainText('Playback stopped.');
});
