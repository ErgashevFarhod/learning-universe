import {ArrowUpRight, ChevronDown, CodeXml, FilePlus2, FolderOpen, Radio, Search} from 'lucide-react';
import activityBar from './assets/html01/activity-bar.png';
import emmet from './assets/html01/emmet.png';
import materialIcons from './assets/html01/material-icons.png';
import type {Language} from './worlds';
import './html-first-lesson-guide.css';

export function HtmlFirstLessonGuide({step, language}: {step: 'file' | 'live-server'; language: Language}) {
    const ru = language === 'ru';
    if (step === 'file') {
        return <div className="html01-guide">
            <figure>
                <div className="html01-editor" aria-hidden="true">
                    <div className="html01-panel-title">EXPLORER</div>
                    <div className="html01-row">
                        <ChevronDown size={16}/>
                        <FolderOpen size={18}/>
                        <span>learning-journal</span>
                        <span className="html01-marker"><FilePlus2 size={17}/> New File</span>
                    </div>
                    <div className="html01-file"><CodeXml size={17}/> index.html</div>
                </div>
                <figcaption>{ru ? 'Схема Explorer. New File находится рядом с именем открытой папки.' : 'Explorer chizmasi. New File tugmasi ochilgan papka nomi yonida.'}</figcaption>
            </figure>
            <figure>
                <a className="html01-image-link" href={emmet} target="_blank" rel="noreferrer">
                    <img src={emmet} alt={ru ? 'Открыть крупнее. В index.html выбрана подсказка Emmet Abbreviation' : 'Kattaroq ochish. index.html faylida Emmet Abbreviation taklifi tanlangan'}/>
                </a>
                <figcaption>{ru ? 'В этом списке выберите первую строку и нажмите Enter.' : 'Ro‘yxatning birinchi qatorini tanlab Enter bosing.'}</figcaption>
            </figure>
        </div>;
    }

    return <div className="html01-guide">
        <figure>
            <div className="html01-editor">
                <div className="html01-extension-window">
                    <div className="html01-activity">
                        <img src={activityBar} alt={ru ? 'Левая панель VS Code со значком Extensions в выделенной рамке' : 'VS Code chap panelida Extensions belgisi ramka ichida ko‘rsatilgan'}/>
                        <span aria-hidden="true"/>
                    </div>
                    <div className="html01-extension-panel">
                        <div className="html01-panel-title">EXTENSIONS</div>
                        <div className="html01-search"><Search size={15}/> Live Server</div>
                        <div className="html01-result">
                            <strong>Live Server</strong>
                            <span>Ritwick Dey</span>
                            <span className="html01-marker">Install</span>
                        </div>
                    </div>
                </div>
                <div className="html01-status"><span>HTML</span><span>UTF-8</span><span className="html01-marker"><Radio size={15}/> Go Live</span></div>
            </div>
            <figcaption>{ru ? 'Слева — скриншот полосы VS Code. Справа — схема поиска, внизу — место кнопки запуска после установки.' : 'Chapda VS Code paneli skrinshoti. O‘ngda qidiruv chizmasi, pastda o‘rnatishdan keyingi ishga tushirish tugmasi joyi.'}</figcaption>
        </figure>
        <a href="https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer" target="_blank" rel="noreferrer">
            Live Server · Visual Studio Marketplace <ArrowUpRight size={15}/>
        </a>
    </div>;
}

export function HtmlFileIconTip({language}: {language: Language}) {
    const ru = language === 'ru';
    return <details className="html01-guide html01-optional">
        <summary>{ru ? 'По желанию · Цветные иконки папок и файлов' : 'Ixtiyoriy · Papka va fayllar uchun rangli belgilar'}</summary>
        <p>{ru
            ? 'В той же панели Extensions найдите Material Icon Theme от Philipp Kief и нажмите Install. Затем выберите Set File Icon Theme, как на скриншоте, и укажите Material Icon Theme. Изменятся только значки файлов и папок в Explorer.'
            : 'Shu Extensions panelida Philipp Kief chiqargan Material Icon Theme kengaytmasini topib, Install tugmasini bosing. Skrinshotdagidek Set File Icon Theme tugmasini bosing va Material Icon Theme mavzusini tanlang. Faqat Explorerdagi fayl va papka belgilari o‘zgaradi.'}</p>
        <figure>
            <a className="html01-image-link" href={materialIcons} target="_blank" rel="noreferrer">
                <img src={materialIcons} alt={ru ? 'Открыть крупнее. Карточка Material Icon Theme с кнопкой Set File Icon Theme' : 'Kattaroq ochish. Material Icon Theme oynasida Set File Icon Theme tugmasi'}/>
            </a>
        </figure>
        <a href="https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme" target="_blank" rel="noreferrer">
            Material Icon Theme · Visual Studio Marketplace <ArrowUpRight size={15}/>
        </a>
    </details>;
}
