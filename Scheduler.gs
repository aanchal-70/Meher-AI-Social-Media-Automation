// Standalone example. Keep the webhook URL in Script Properties.
function generateMeherPost() {
  const url = PropertiesService.getScriptProperties().getProperty('MEHER_WEBHOOK_URL');
  if (!url || !url.startsWith('https://')) throw new Error('Configure MEHER_WEBHOOK_URL');
  const response = UrlFetchApp.fetch(url, {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({action: 'generate', source: 'daily_scheduler'}),
    muteHttpExceptions: true
  });
  const status = response.getResponseCode();
  if (status < 200 || status >= 300) throw new Error('Webhook HTTP ' + status);
}

function installDailyTrigger() {
  const handler = 'generateMeherPost';
  const exists = ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === handler);
  if (!exists) {
    ScriptApp.newTrigger(handler).timeBased().everyDays(1)
      .atHour(9).nearMinute(0).inTimezone('Asia/Kolkata').create();
  }
}
