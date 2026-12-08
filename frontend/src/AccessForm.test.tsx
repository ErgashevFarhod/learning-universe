// @vitest-environment jsdom
import {afterEach,describe,it,expect,vi} from 'vitest';
import {render,screen,cleanup} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {AccessForm,accessText} from './AccessForm';
import {api} from './api';
vi.mock('./api',()=>({api:vi.fn()}));
const mocked=vi.mocked(api);
afterEach(()=>{cleanup();vi.resetAllMocks();window.history.replaceState(null,'','/')});
describe('Invitation and reset forms',()=>{
 it('offers login and teacher recovery without open registration or Google',()=>{
  render(<AccessForm language="ru" link={null} onSession={()=>{}}/>);
  expect(screen.getByText(accessText.ru.only)).toBeTruthy();expect(screen.getByText(accessText.ru.forgot)).toBeTruthy();
  expect(screen.queryByRole('button',{name:/Google|Создать/})).toBeNull();
 });
 it('registers with token and matching passwords, then removes fragment',async()=>{
  mocked.mockResolvedValue({status:'approved'});const onSession=vi.fn();const user=userEvent.setup();
  window.history.replaceState(null,'','/#/invite/token');
  render(<AccessForm language="ru" link={{kind:'invite',token:'token'}} onSession={onSession}/>);
  await user.type(await screen.findByLabelText('Никнейм'),'ali');
  await user.type(screen.getByLabelText('Пароль',{exact:true}),'Personal-password-482!');
  await user.type(screen.getByLabelText('Повторите пароль'),'Personal-password-482!');
  await user.click(screen.getByRole('button',{name:'Создать аккаунт'}));
  expect(mocked).toHaveBeenCalledWith('access-links/redeem/',{kind:'invite',token:'token',username:'ali',password:'Personal-password-482!',confirmation:'Personal-password-482!'});
  expect(onSession).toHaveBeenCalled();expect(window.location.hash).toBe('');
 });
 it('explains expired links without presenting a registration form',async()=>{
  mocked.mockResolvedValueOnce({status:'guest'}).mockRejectedValueOnce(new Error('link_invalid'));
  render(<AccessForm language="uz" link={{kind:'invite',token:'bad'}} onSession={()=>{}}/>);
  expect(await screen.findByRole('alert')).toHaveProperty('textContent',accessText.uz.invalid);
  expect(screen.queryByLabelText('Taxallus')).toBeNull();
 });
 it('resets without a nickname and then offers login',async()=>{
  mocked.mockResolvedValue({status:'guest'});const user=userEvent.setup();
  render(<AccessForm language="ru" link={{kind:'reset',token:'reset-token'}} onSession={()=>{}}/>);
  await user.type(await screen.findByLabelText('Пароль',{exact:true}),'Personal-password-482!');
  expect(screen.queryByLabelText('Никнейм')).toBeNull();
  await user.type(screen.getByLabelText('Повторите пароль'),'Personal-password-482!');
  await user.click(screen.getByRole('button',{name:'Сохранить пароль'}));
  expect(await screen.findByText(accessText.ru.done)).toBeTruthy();expect(screen.getByLabelText('Никнейм')).toBeTruthy();
 });
});
