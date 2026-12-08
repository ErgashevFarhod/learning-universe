// A fresh deterministic stdin queue for each run. No prompts or server requests.
export function createInputQueue(raw = '') {
 if (typeof raw !== 'string' || raw.length > 8000) throw new Error('Input limit: 8000 characters');
 const normalized = raw.replace(/\r\n?/g, '\n');
 const lines = normalized === '' ? [] : normalized.split('\n');
 if (normalized.endsWith('\n')) lines.pop();
 let index = 0;
 return () => index < lines.length ? lines[index++] : undefined;
}
