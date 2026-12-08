export const htmlPracticeByLesson: Readonly<Record<string, string>> = {
 'html-document': 'html-task-document',
 'html-text': 'html-task-article',
 'html-paths': 'html-task-paths',
 'html-tables': 'html-task-table',
 'html-forms': 'html-task-form',
 'html-form-choices': 'html-task-form-choices',
 'css-start': 'css-practice-01',
 'css-selectors': 'css-practice-02',
 'css-colors': 'css-practice-03',
 'css-typography': 'css-practice-04',
 'css-box-model': 'css-practice-05',
 'css-display': 'css-practice-06',
 'css-flexbox': 'css-practice-07',
 'css-position': 'css-practice-08',
 'css-responsive': 'css-practice-09',
 'html-css-project': 'css-practice-10',
 'bulma-layout': 'bulma-practice-01',
 'bulma-components': 'bulma-practice-02',
 'django-01-request': 'django-practice-01',
 'django-02-project-app': 'django-practice-02',
};

/** Django lessons already rewritten in the HTML/CSS notes format. */
export const djangoNotesLessons: ReadonlySet<string> = new Set(['django-01-request','django-02-project-app']);

export function restoreHtmlBookmark(parts: string[]) {
 if (parts[0] !== 'html') return parts[2] || null;
 if (parts[1] === 'lessons' && parts[2] === 'html-links') {
  const url = new URL(location.href);
  const screen = url.searchParams.get('screen');
  if (screen?.startsWith('html-links:')) url.searchParams.set('screen', screen.replace('html-links:', 'html-text:'));
  url.hash = '/html/lessons/html-text';
  history.replaceState(history.state, '', url);
  return 'html-text';
 }
 if (parts[1] === 'tasks' && parts[2] === 'html-task-navigation') return 'html-task-article';
 return parts[2] || null;
}
