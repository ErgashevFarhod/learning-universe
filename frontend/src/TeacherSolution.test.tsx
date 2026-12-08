// @vitest-environment jsdom
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {TeacherSolution} from './TeacherSolution';
import {api} from './api';
vi.mock('./api',()=>({api:vi.fn()}));
afterEach(()=>{cleanup();vi.resetAllMocks()});
it('does not request or render code until the teacher expands the control',async()=>{
 vi.mocked(api).mockResolvedValue({code:'print("private answer")',files:[]});const user=userEvent.setup();render(<TeacherSolution slug="python-lesson-01-tasks" taskKey="task-01" language="ru"/>);
 expect(api).not.toHaveBeenCalled();expect(screen.queryByText(/private answer/)).toBeNull();
 await user.click(screen.getByText('Решение · только для учителя'));
 await waitFor(()=>expect(document.querySelector('.teacher-task-solution code')?.textContent).toContain('private answer'));
 expect(api).toHaveBeenCalledWith('content/python-lesson-01-tasks/teacher-solution/task-01/');
});
it('shows no code on a denied fresh request',async()=>{
 vi.mocked(api).mockRejectedValue(new Error('access_required'));const user=userEvent.setup();render(<TeacherSolution slug="python-lesson-01-tasks" taskKey="task-01" language="uz"/>);
 await user.click(screen.getByText('Yechim · faqat o‘qituvchi uchun'));await screen.findByRole('alert');expect(document.querySelector('.teacher-task-solution code')).toBeNull();
});
