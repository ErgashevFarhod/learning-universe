import {expect, it} from 'vitest';
import {autoCode} from './TaskText';

it('highlights code tokens in plain task text and keeps explicit markup', () => {
 expect(autoCode('Повторите карточку: фон #eee4ff, отступ 20px, не используйте opacity.'))
  .toBe('Повторите карточку: фон `#eee4ff`, отступ `20px`, не используйте opacity.');
 expect(autoCode('Свойство background-color и файл pages/about.html, тег h2.'))
  .toBe('Свойство `background-color` и файл `pages/about.html`, тег `h2`.');
 expect(autoCode('Уже `color: red` и **важно**, Space Club')).toBe('Уже `color: red` и **важно**, Space Club');
});
