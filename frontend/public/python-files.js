// Only small, flat virtual lesson files. Never host filesystem paths.
export function validateFiles(files = []) {
 if (!Array.isArray(files) || files.length > 3) throw new Error('Invalid lesson files');
 const names = new Set(); let total = 0;
 for (const file of files) {
  if (!file || Object.keys(file).sort().join(',') !== 'code,name' ||
      typeof file.name !== 'string' || !/^[a-z][a-z0-9_-]{0,49}\.(py|txt|json)$/.test(file.name) ||
      /^(main|math|random|json|sys|os|builtins|types|collections|pathlib)\.py$/.test(file.name) || names.has(file.name) ||
      typeof file.code !== 'string' || file.code.length > 12000) throw new Error('Invalid lesson file');
  names.add(file.name); total += file.code.length;
 }
 if (total > 24000) throw new Error('Lesson files too large');
 return files;
}
