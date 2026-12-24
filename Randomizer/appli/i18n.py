"""Traductions : toutes celles de textes.py (lues, jamais modifiées) + les quelques textes propres à l'appli.

Ordre des langues : celui de textes.ORDRE (fr, en, ja, es, pt, ru, zh, de, it)."""
import textes


def trois(en, ja, zh):
    """Texte de la Linux Edition, dans les seules langues proposées (anglais, japonais, chinois)."""
    return tuple({"ja": ja, "zh": zh}.get(code, en) for code in textes.ORDRE)


# Textes nouveaux du prototype (9 langues, même ordre que textes.ORDRE)
NOUVEAUX = {
    "nav_accueil": ("Accueil", "Home", "ホーム", "Inicio", "Início", "Главная", "主页", "Start", "Home"),
    "nav_seed": ("Ma seed", "My seed", "マイシード", "Mi seed", "Minha seed", "Мой сид", "我的种子", "Mein Seed",
                 "Il mio seed"),
    "nav_projet": ("Projet", "Project", "プロジェクト", "Proyecto", "Projeto", "Проект", "项目", "Projekt", "Progetto"),
    "accueil_sous": ("Trois étapes, une seule fois : le jeu, la DLL, puis une seed.",
                     "Three one-time steps: the game, the DLL, then a seed.",
                     "最初に一度だけ：ゲーム、DLL、そしてシード。",
                     "Tres pasos, una sola vez: el juego, la DLL y una seed.",
                     "Três passos, uma única vez: o jogo, a DLL e uma seed.",
                     "Три шага, один раз: игра, DLL, затем сид.",
                     "三个步骤，只需一次：游戏、DLL，然后是种子。",
                     "Drei einmalige Schritte: das Spiel, die DLL, dann ein Seed.",
                     "Tre passaggi, una volta sola: il gioco, la DLL, poi un seed."),
    "etape_jeu": ("Dossier du jeu", "Game folder", "ゲームフォルダー", "Carpeta del juego", "Pasta do jogo",
                  "Папка игры", "游戏文件夹", "Spielordner", "Cartella del gioco"),
    "etape_dll": ("DLL du randomizer", "Randomizer DLL", "ランダマイザーDLL", "DLL del randomizer",
                  "DLL do randomizer", "DLL рандомайзера", "随机器 DLL", "Randomizer-DLL", "DLL del randomizer"),
    "etape_seed": ("Seed installée", "Installed seed", "導入済みシード", "Seed instalada", "Seed instalada",
                   "Установленный сид", "已安装的种子", "Installierter Seed", "Seed installato"),
    "recherche_jeu": ("Vérification du jeu…", "Checking the game…", "ゲームを確認中…", "Comprobando el juego…",
                      "Verificando o jogo…", "Проверка игры…", "正在检查游戏…", "Spiel wird geprüft…",
                      "Verifica del gioco…"),
    "aller_generer": ("Créer une seed", "Create a seed", "シードを作成", "Crear una seed", "Criar uma seed",
                      "Создать сид", "创建种子", "Seed erstellen", "Crea un seed"),
    "prereglages": ("Préréglages", "Presets", "プリセット", "Ajustes rápidos", "Predefinições", "Пресеты", "预设",
                    "Vorlagen", "Preimpostazioni"),
    "preset_decouverte": ("Découverte", "Discovery", "おためし", "Descubrimiento", "Descoberta", "Знакомство", "入门",
                          "Einstieg", "Scoperta"),
    "preset_classique": ("Classique", "Classic", "クラシック", "Clásico", "Clássico", "Классика", "经典", "Klassisch",
                         "Classico"),
    "preset_chaos": ("Chaos", "Chaos", "カオス", "Caos", "Caos", "Хаос", "混沌", "Chaos", "Caos"),
    "options_actives": ("{n} options actives", "{n} active options", "有効なオプション {n} 個",
                        "{n} opciones activas", "{n} opções ativas", "Активных опций: {n}", "{n} 个选项已启用",
                        "{n} aktive Optionen", "{n} opzioni attive"),
    "option_active": ("{n} option active", "{n} active option", "有効なオプション {n} 個", "{n} opción activa",
                      "{n} opção ativa", "Активных опций: {n}", "{n} 个选项已启用", "{n} aktive Option",
                      "{n} opzione attiva"),
    "resume": ("Votre seed", "Your seed", "あなたのシード", "Tu seed", "Sua seed", "Ваш сид", "你的种子", "Dein Seed",
               "Il tuo seed"),
    "install_jeu_lance": ("Le jeu est lancé : ferme-le avant d'installer quoi que ce soit dans son dossier.",
                          "The game is running: close it before installing anything in its folder.",
                          "ゲームが起動中です。フォルダーに何かを導入する前に閉じてください。",
                          "El juego está abierto: ciérralo antes de instalar nada en su carpeta.",
                          "O jogo está aberto: feche-o antes de instalar algo na pasta dele.",
                          "Игра запущена: закройте её, прежде чем что-либо устанавливать в её папку.",
                          "游戏正在运行：请先关闭游戏，再向其文件夹安装任何内容。",
                          "Das Spiel läuft: Schließe es, bevor du etwas in seinem Ordner installierst.",
                          "Il gioco è avviato: chiudilo prima di installare qualcosa nella sua cartella."),
    "jeu_tourne": ("Jeu en cours", "Game running", "ゲーム実行中", "Juego en curso", "Jogo em execução",
                   "Игра запущена", "游戏运行中", "Spiel läuft", "Gioco in corso"),
    "journal": ("Journal", "Log", "ログ", "Registro", "Registro", "Журнал", "日志", "Protokoll", "Registro"),
    "credits": ("Crédits", "Credits", "クレジット", "Créditos", "Créditos", "Авторы", "致谢", "Mitwirkende", "Crediti"),
    "ap_yaml_difficulte": (
        "Pas de .yaml créé : Archipelago ne prend pas encore en charge {perso} en {diff}. Choisis dans l'onglet "
        "Générer une combinaison acceptée ({acceptes}), puis recrée le .yaml.",
        "No .yaml created: Archipelago does not support {perso} on {diff} yet. In the Generate tab, pick a supported "
        "combination ({acceptes}), then create the .yaml again.",
        ".yaml は作成されませんでした：Archipelago は {perso}（{diff}）にまだ対応していません。シード生成タブで対応する"
        "組み合わせ（{acceptes}）を選んでから、もう一度 .yaml を作成してください。",
        "No se ha creado el .yaml: Archipelago aún no admite a {perso} en {diff}. En la pestaña Generar, elige una "
        "combinación admitida ({acceptes}) y vuelve a crear el .yaml.",
        "Nenhum .yaml criado: o Archipelago ainda não suporta {perso} em {diff}. Na aba Gerar, escolha uma "
        "combinação suportada ({acceptes}) e crie o .yaml de novo.",
        ".yaml не создан: Archipelago пока не поддерживает {perso} на сложности «{diff}». Во вкладке генерации "
        "выберите поддерживаемый вариант ({acceptes}) и создайте .yaml заново.",
        "未创建 .yaml：Archipelago 暂不支持 {perso}（{diff}）。请在“生成”页选择受支持的组合（{acceptes}），然后重新创建 .yaml。",
        "Keine .yaml erstellt: Archipelago unterstützt {perso} auf {diff} noch nicht. Wähle im Tab Generieren eine "
        "unterstützte Kombination ({acceptes}) und erstelle die .yaml erneut.",
        "Nessun .yaml creato: Archipelago non supporta ancora {perso} in {diff}. Nella scheda Genera scegli una "
        "combinazione supportata ({acceptes}), poi ricrea il .yaml."),
    "ap_yaml_reprend": (
        "Le .yaml reprend le personnage, la difficulté et les options de l'onglet Générer : {choix}.",
        "The .yaml uses the character, difficulty and options of the Generate tab: {choix}.",
        ".yaml にはシード生成タブのキャラクター、難易度、オプションが使われます：{choix}。",
        "El .yaml usa el personaje, la dificultad y las opciones de la pestaña Generar: {choix}.",
        "O .yaml usa o personagem, a dificuldade e as opções da aba Gerar: {choix}.",
        ".yaml использует персонажа, сложность и опции вкладки генерации: {choix}.",
        ".yaml 使用“生成”页中的角色、难度和选项：{choix}。",
        "Die .yaml übernimmt Figur, Schwierigkeit und Optionen aus dem Tab Generieren: {choix}.",
        "Il .yaml usa personaggio, difficoltà e opzioni della scheda Genera: {choix}."),
    "role_nico": ("Bêta-test, relevés des objets et relevés complets de Chris et Jill en Expert · aide aux relevés des ennemis · beaucoup d'idées de fonctions et de conseils sur le design de l'appli\nIdée de Chris qui tire au lance-roquettes sur le traîneau de Noël",
                  "Beta testing, item surveys and full surveys of Chris and Jill on Expert · help with the enemy surveys · many feature ideas and much advice on the app's design\nIdea of Chris firing the rocket launcher at Santa's sleigh",
                  "ベータテスト、アイテム調査、クリスとジル（エキスパート）の全調査・敵の調査への協力・多くの機能の提案とアプリのデザインへの助言\nサンタのそりをロケットランチャーで撃つクリスのアイデア",
                  "Pruebas beta, registro de objetos y registro completo de Chris y Jill en Experto · ayuda con el registro de enemigos · muchas ideas de funciones y consejos sobre el diseño de la aplicación\nIdea de Chris disparando el lanzacohetes al trineo de Navidad",
                  "Testes beta, levantamento dos itens e levantamentos completos de Chris e Jill no Especialista · ajuda no levantamento dos inimigos · muitas ideias de funções e conselhos sobre o design do aplicativo\nIdeia do Chris disparando o lança-foguetes no trenó de Natal",
                  "Бета-тестирование, сбор предметов и полный обход за Криса и Джилл на «Эксперте» · помощь в сборе данных о врагах · много идей новых функций и советов по дизайну приложения\nИдея с Крисом, стреляющим из ракетницы по саням Санты",
                  "测试、物品记录及克里斯和吉尔“专家”难度的完整记录 · 协助记录敌人 · 提出许多功能创意和应用设计建议\n克里斯用火箭筒射击圣诞雪橇的创意",
                  "Betatest, Erfassung der Gegenstände und vollständige Erfassung von Chris und Jill auf Experte · Hilfe bei der Erfassung der Gegner · viele Ideen für Funktionen und Ratschläge zum Design der App\nIdee: Chris schießt mit dem Raketenwerfer auf den Weihnachtsschlitten",
                  "Beta test, rilevamento degli oggetti e rilevamenti completi di Chris e Jill in Esperto · aiuto nel rilevamento dei nemici · molte idee per le funzioni e consigli sul design dell'app\nIdea di Chris che spara con il lanciarazzi alla slitta di Natale"),
    "ap_tuile_active": ("Archipelago activé", "Archipelago enabled", "Archipelago 有効", "Archipelago activado",
                        "Archipelago ativado", "Archipelago включён", "Archipelago 已启用", "Archipelago aktiviert",
                        "Archipelago attivato"),
    "ap_tuile_inactive": ("Archipelago désactivé", "Archipelago disabled", "Archipelago 無効", "Archipelago desactivado",
                          "Archipelago desativado", "Archipelago выключен", "Archipelago 未启用",
                          "Archipelago deaktiviert", "Archipelago disattivato"),
    "role_nefer": ("Bêta-test, relevés des objets et relevés complets de Jill en Très facile et Normal, et de Chris en Normal · aide aux relevés des ennemis · beaucoup d'idées de fonctions et de conseils sur le design de l'appli",
                   "Beta testing, item surveys and full surveys of Jill on Very Easy and Normal, and Chris on Normal · help with the enemy surveys · many feature ideas and much advice on the app's design",
                   "ベータテスト、アイテム調査、ジル（ベリーイージー、ノーマル）とクリス（ノーマル）の全調査・敵の調査への協力・多くの機能の提案とアプリのデザインへの助言",
                   "Pruebas beta, registro de objetos y registro completo de Jill en Muy fácil y Normal, y de Chris en Normal · ayuda con el registro de enemigos · muchas ideas de funciones y consejos sobre el diseño de la aplicación",
                   "Testes beta, levantamento dos itens e levantamentos completos de Jill no Muito fácil e Normal, e de Chris no Normal · ajuda no levantamento dos inimigos · muitas ideias de funções e conselhos sobre o design do aplicativo",
                   "Бета-тестирование, сбор предметов и полный обход за Джилл на «Очень легко» и «Нормально» и за Криса на «Нормально» · помощь в сборе данных о врагах · много идей новых функций и советов по дизайну приложения",
                   "测试、物品记录及吉尔“非常简单”和“普通”、克里斯“普通”难度的完整记录 · 协助记录敌人 · 提出许多功能创意和应用设计建议",
                   "Betatest, Erfassung der Gegenstände und vollständige Erfassung von Jill auf Sehr leicht und Normal sowie Chris auf Normal · Hilfe bei der Erfassung der Gegner · viele Ideen für Funktionen und Ratschläge zum Design der App",
                   "Beta test, rilevamento degli oggetti e rilevamenti completi di Jill in Molto facile e Normale, e di Chris in Normale · aiuto nel rilevamento dei nemici · molte idee per le funzioni e consigli sul design dell'app"),
    "role_bana": ("Création du logo\nIdée du danseur d'Halloween",
                  "Logo design\nIdea for the Halloween dancer",
                  "ロゴ制作\nハロウィンのダンサーの発案",
                  "Creación del logotipo\nIdea del bailarín de Halloween",
                  "Criação do logotipo\nIdeia do dançarino de Halloween",
                  "Создание логотипа\nИдея танцора на Хэллоуин",
                  "标志设计\n万圣节舞者的创意",
                  "Gestaltung des Logos\nIdee für den Halloween-Tänzer",
                  "Creazione del logo\nIdea del ballerino di Halloween"),
    "role_arver": ("Test et relevés complets de Chris en Très facile et Jill en Facile", "Testing and full surveys of Chris on Very Easy and Jill on Easy",
                   "テスト、クリス（ベリーイージー）とジル（イージー）の全調査", "Pruebas y registro completo de Chris en Muy fácil y Jill en Fácil",
                   "Testes e levantamentos completos de Chris no Muito fácil e Jill no Fácil", "Тесты и полный обход за Криса на «Очень легко» и Джилл на «Легко»",
                   "测试及克里斯“非常简单”和吉尔“简单”难度的完整记录", "Tests und vollständige Erfassung von Chris auf Sehr leicht und Jill auf Leicht",
                   "Test e rilevamenti completi di Chris in Molto facile e Jill in Facile"),
    "maj_installer": ("Mettre à jour", "Update", "アップデート", "Actualizar", "Atualizar", "Обновить", "更新",
                      "Aktualisieren", "Aggiorna"),
    "aucun_prereglage": ("Aucun préréglage", "No preset", "プリセットなし", "Sin ajuste rápido", "Sem predefinição",
                         "Без пресета", "无预设", "Keine Vorlage", "Nessuna preimpostazione"),
    "carte_armes_malle": ("Armes & Malle", "Weapons & item box", "武器とアイテムボックス", "Armas y baúl",
                          "Armas e baú", "Оружие и сундук", "武器与道具箱", "Waffen & Kiste", "Armi e baule"),
    "prereglage_enregistrer": ("+ Enregistrer mes options…", "+ Save my options…", "＋ 現在の設定を保存…",
                               "+ Guardar mis opciones…", "+ Salvar minhas opções…", "+ Сохранить мои настройки…",
                               "＋ 保存我的选项…", "+ Meine Optionen speichern…", "+ Salva le mie opzioni…"),
    "prereglage_nouveau": ("Nouveau préréglage", "New preset", "新しいプリセット", "Nuevo ajuste rápido",
                           "Nova predefinição", "Новый пресет", "新预设", "Neue Vorlage", "Nuova preimpostazione"),
    "prereglage_nom": (
        "Donne un nom à ce préréglage. Il retiendra toutes les options cochées, listes d'armes, de clés et d'objets "
        "d'énigme comprises (pas le personnage ni la difficulté).",
        "Name this preset. It will keep every ticked option, including the weapon, key and puzzle item lists (not "
        "the character or the difficulty).",
        "このプリセットに名前を付けてください。武器・鍵・謎解きアイテムのリストを含め、チェックしたオプションをすべて記憶します（キャラクターと難易度は除く）。",
        "Ponle un nombre a este ajuste. Guardará todas las opciones marcadas, incluidas las listas de armas, llaves "
        "y objetos de puzle (no el personaje ni la dificultad).",
        "Dê um nome a esta predefinição. Ela guardará todas as opções marcadas, incluindo as listas de armas, chaves "
        "e itens de enigma (não o personagem nem a dificuldade).",
        "Назовите этот пресет. Он запомнит все отмеченные опции, включая списки оружия, ключей и предметов для "
        "головоломок (но не персонажа и сложность).",
        "为此预设命名。它会记住所有勾选的选项，包括武器、钥匙和解谜道具列表（不含角色和难度）。",
        "Gib dieser Vorlage einen Namen. Sie merkt sich alle angehakten Optionen samt Waffen-, Schlüssel- und "
        "Rätselobjektlisten (nicht Figur und Schwierigkeit).",
        "Dai un nome a questa preimpostazione. Ricorderà tutte le opzioni spuntate, comprese le liste di armi, "
        "chiavi e oggetti degli enigmi (non il personaggio né la difficoltà)."),
    "prereglage_enregistre": ("Préréglage « {nom} » enregistré", "Preset \"{nom}\" saved", "プリセット「{nom}」を保存しました",
                              "Ajuste «{nom}» guardado", "Predefinição \"{nom}\" salva", "Пресет «{nom}» сохранён",
                              "预设“{nom}”已保存", "Vorlage „{nom}“ gespeichert", "Preimpostazione «{nom}» salvata"),
    "prereglage_supprimer": ("Supprimer ce préréglage", "Delete this preset", "このプリセットを削除",
                             "Eliminar este ajuste", "Excluir esta predefinição", "Удалить этот пресет", "删除此预设",
                             "Diese Vorlage löschen", "Elimina questa preimpostazione"),
    "prereglage_supprimer_texte": (
        "Supprimer le préréglage « {nom} » ? Les options cochées en ce moment ne changent pas.",
        "Delete the preset \"{nom}\"? The options ticked right now stay as they are.",
        "プリセット「{nom}」を削除しますか？現在チェックしているオプションは変わりません。",
        "¿Eliminar el ajuste «{nom}»? Las opciones marcadas ahora no cambian.",
        "Excluir a predefinição \"{nom}\"? As opções marcadas agora não mudam.",
        "Удалить пресет «{nom}»? Отмеченные сейчас опции не изменятся.",
        "删除预设“{nom}”？当前勾选的选项保持不变。",
        "Vorlage „{nom}“ löschen? Die gerade angehakten Optionen bleiben, wie sie sind.",
        "Eliminare la preimpostazione «{nom}»? Le opzioni spuntate ora restano come sono."),
    "enregistrer": ("Enregistrer", "Save", "保存", "Guardar", "Salvar", "Сохранить", "保存", "Speichern", "Salva"),
    "annuler": ("Annuler", "Cancel", "キャンセル", "Cancelar", "Cancelar", "Отмена", "取消", "Abbrechen", "Annulla"),
    "supprimer": ("Supprimer", "Delete", "削除", "Eliminar", "Excluir", "Удалить", "删除", "Löschen", "Elimina"),
    "discord_question": (
        "Afficher ta partie sur Discord ?", "Show your game on Discord?", "Discordにプレイ状況を表示しますか？",
        "¿Mostrar tu partida en Discord?", "Mostrar sua partida no Discord?", "Показывать твою игру в Discord?",
        "在 Discord 上显示你的游戏？", "Dein Spiel auf Discord zeigen?", "Mostrare la tua partita su Discord?"),
    "discord_plus_tard": (
        "Ce choix peut être changé dans « {page} ».", "You can change this later in “{page}”.",
        "この設定は後から「{page}」で変更できます。", "Puedes cambiarlo más tarde en «{page}».",
        "Você pode mudar isso depois em “{page}”.", "Это можно изменить позже в разделе «{page}».",
        "以后可以在“{page}”中更改。", "Das kannst du später unter „{page}“ ändern.",
        "Puoi cambiarlo in seguito in «{page}»."),
    "discord_oui": ("Afficher", "Show it", "表示する", "Mostrar", "Mostrar", "Показывать", "显示", "Zeigen", "Mostra"),
    "discord_non": ("Ne pas afficher", "Don't show it", "表示しない", "No mostrar", "Não mostrar", "Не показывать",
                    "不显示", "Nicht zeigen", "Non mostrare"),
    "credits_fork": ("Édition Linux", "Linux Edition", "Linux Edition", "Edición Linux", "Edição Linux",
                     "Версия для Linux", "Linux 版", "Linux-Ausgabe", "Edizione Linux"),
    "credits_fork_role": ("Responsable de ce fork", "Maker of this fork", "このフォークの制作者", "Responsable de este fork",
                          "Responsável por este fork", "Автор этого форка", "此分支的制作者", "Betreut diesen Fork",
                          "Cura questo fork"),
    "accueil_sous_linux": trois("Four steps to get started: the game, the DLL, a seed and the Steam launch option.",
                                "はじめに4つの手順：ゲーム、DLL、シード、Steam の起動オプション。",
                                "开始前的四个步骤：游戏、DLL、种子和 Steam 启动选项。"),
    "etape_lancement": trois("Steam launch option", "Steam の起動オプション", "Steam 启动选项"),
    "lancement_ok": trois("Already set in Steam", "Steam に設定済み", "已在 Steam 中设置"),
    "lancement_absent": trois("Not found in Steam", "Steam に見つかりません", "未在 Steam 中找到"),
    "lancement_inconnu": trois("Could not check Steam's settings", "Steam の設定を確認できませんでした",
                               "无法检查 Steam 的设置"),
    "lancement_note": trois(
        "Paste this once in Steam (game Properties → Launch Options) so the DLL is loaded. Already done? Steam may only save it when it closes.",
        "DLL を読み込むため、これを Steam（ゲームのプロパティ → 起動オプション）に一度だけ貼り付けてください。設定済みの場合、Steam を終了するまで保存されないことがあります。",
        "请将此选项粘贴到 Steam（游戏属性 → 启动选项）一次，以便加载 DLL。已经设置过？Steam 可能在关闭时才会保存。"),
    "lancement_note_ok": trois("Nothing to do: Proton will load the DLL.", "操作は不要です：Proton が DLL を読み込みます。",
                               "无需操作：Proton 会加载 DLL。"),
    "choix_perso": trois("Character", "キャラクター", "角色"),
    "choix_type": trois("Game type", "ゲームの種類", "游戏类型"),
    "choix_difficulte": trois("Difficulty", "難易度", "难度"),
    # page Générer : une phrase par option (« court_ » + variable), le texte complet derrière « Détails »
    "details": trois(
        "Details",
        "詳細",
        "详情"),
    "besoin": trois(
        "Turn on first: {options}",
        "先にオンにする項目：{options}",
        "请先开启：{options}"),
    "besoin_ou": trois(
        " or ",
        " または ",
        " 或 "),
    "besoin_fichiers": trois(
        "Extract the enemy files first (above)",
        "先に上の「敵のファイル」を抽出してください",
        "请先提取上方的敌人文件"),
    "liste_compte": trois(
        "{n} of {total} selected",
        "{total} 個中 {n} 個を選択",
        "已选 {n}/{total}"),
    "liste_tout": trois(
        "Select all",
        "すべて選択",
        "全选"),
    "liste_rien": trois(
        "Select none",
        "すべて解除",
        "全不选"),
    "chaos_intro": trois(
        "These options can ruin a run. Keep several saves.",
        "ゲームが進められなくなることがあります。セーブデータを複数残してください。",
        "这些选项可能毁掉一局游戏。请保留多个存档。"),
    "chaos_logique": trois(
        "Game logic",
        "ロジック",
        "游戏逻辑"),
    "chaos_objets": trois(
        "Story items in risky places",
        "重要アイテムの危険な配置",
        "重要物品的危险位置"),
    "chaos_mort": trois(
        "Weapons and explosions",
        "武器と爆発",
        "武器与爆炸"),
    "risque_bloque": trois(
        "Can get stuck",
        "詰む可能性",
        "可能卡关"),
    "risque_fin": trois(
        "May be unwinnable",
        "クリア不能の可能性",
        "可能无法通关"),
    "risque_perte": trois(
        "Items can be lost",
        "アイテム消失",
        "可能丢失物品"),
    "risque_mort": trois(
        "Instant death",
        "即死",
        "即死"),
    "risque_faible": trois(
        "Weak start",
        "厳しい序盤",
        "开局艰难"),
    "court_visibles": trois(
        "See the new item in the room before you pick it up.",
        "拾う前に、部屋で新しいアイテムが見えます。",
        "拾取前就能在房间里看到新物品。"),
    "court_cle_placard": trois(
        "The costume room key is in the item box from the start.",
        "衣装部屋のカギが最初からアイテムボックスに入っています。",
        "服装间的钥匙从一开始就在道具箱里。"),
    "court_arme_depart": trois(
        "You start with one of the shuffled weapons.",
        "シャッフルされた武器のひとつを持って始まります。",
        "开局就有一把随机武器。"),
    "court_couteau": trois(
        "The knife is hidden elsewhere: you may start with no weapon at all.",
        "ナイフは別の場所に隠され、武器なしで始まることがあります。",
        "小刀会藏在别处：开局可能没有任何武器。"),
    "court_cles": trois(
        "Door keys are hidden among the items. The game stays finishable.",
        "ドアの鍵をアイテムに混ぜます。必ずクリアできます。",
        "门钥匙混入物品中。游戏始终可以通关。"),
    "court_enigmes": trois(
        "Cranks, masks, crests and more are hidden among the items. The game stays finishable.",
        "クランクや仮面、紋章などをアイテムに混ぜます。必ずクリアできます。",
        "曲柄、面具、徽章等混入物品中。游戏始终可以通关。"),
    "court_bouteilles": trois(
        "The 4 V-JOLT bottles can be anywhere, maybe too late for Plant 42.",
        "V-JOLT 用の空き瓶4本がどこにでも出ます。植物42に間に合わないこともあります。",
        "4 个 V-JOLT 空瓶可能在任何地方，也许赶不上植物42之战。"),
    "court_bouteilles_avant": trois(
        "The 4 V-JOLT bottles are shuffled, but always reachable before Plant 42.",
        "V-JOLT 用の空き瓶4本を混ぜますが、必ず植物42より前に入手できます。",
        "4 个 V-JOLT 空瓶会随机放置，但总能在植物42之前拿到。"),
    "court_fin_garantie": trois(
        "You can finish the game, but some items and rooms may stay out of reach.",
        "クリアはできますが、入手できないアイテムや入れない部屋が残ることがあります。",
        "可以通关，但有些物品和房间可能始终无法到达。"),
    "court_sans_logique": trois(
        "Keys and puzzle items go anywhere, with no check that you can finish.",
        "鍵と謎解きアイテムを、クリアできるか確認せずに配置します。",
        "钥匙和谜题物品随意放置，不检查能否通关。"),
    "court_serre_dangereuse": trois(
        "Weapons and keys can replace the plants, and the wrong pipe destroys them.",
        "武器や鍵が植物の代わりに置かれ、パイプを間違えると失われます。",
        "武器和钥匙可能取代植物，开错管道就会被毁掉。"),
    "court_fusees": trois(
        "Find the rockets before the heliport, and pick up the item left in their place.",
        "ヘリポートの前に信号弾を見つけ、元の場所のアイテムも拾ってください。",
        "在到达停机坪前找到信号弹，并拾取原位置上的物品。"),
    "court_embleme_dore": trois(
        "Bring the emblem when you take the item in the bar's hidden room, or stay locked in.",
        "バーの隠し部屋でアイテムを取るときはエンブレムが必要です。ないと閉じ込められます。",
        "在酒吧密室拿取物品时必须带着徽章，否则会被锁在里面。"),
    "court_lance_flammes": trois(
        "Have the flamethrower before you take the item in the boulder passage, or be stuck.",
        "大岩の通路のアイテムを取る前に火炎放射器が必要です。ないと進めなくなります。",
        "在巨石通道拿取物品前必须持有火焰喷射器，否则会被困住。"),
    "court_autodefense": trois(
        "Your starting weapon can be this gun, which has a single bullet.",
        "開始時の武器が、弾が1発だけのこの銃になることがあります。",
        "开局武器可能是这把只有一发子弹的手枪。"),
    "court_forest": trois(
        "A zombie covered in grenades can appear in the mansion. Never shoot him.",
        "手榴弾だらけのゾンビが洋館に現れることがあります。撃ってはいけません。",
        "一只挂满手榴弹的僵尸可能出现在洋馆。千万别开枪。"),
    "court_capsule": trois(
        "It explodes if you run, shoot or get attacked while carrying it.",
        "持ったまま走る、撃つ、攻撃を受けると爆発します。",
        "携带时奔跑、开枪或受到攻击都会爆炸。"),
    "court_armes_bonus": trois(
        "Adds weapons with unlimited ammo in place of random items.",
        "ランダムなアイテムの代わりに、無限弾の武器を追加します。",
        "用无限弹药的武器取代随机物品。"),
    "court_ennemis": trois(
        "Other enemies can appear in each room. You choose which ones and how often.",
        "各部屋に別の敵が現れます。種類と頻度を選べます。",
        "各房间可能出现其他敌人。种类和频率由你选择。"),
    "court_portes": trois(
        "Every door can lead somewhere else. The game stays finishable.",
        "すべてのドアの行き先が変わります。必ずクリアできます。",
        "每扇门都可能通向别处。游戏始终可以通关。"),
    "court_portes_serrures": trois(
        "Each key opens different doors than usual.",
        "それぞれの鍵が、いつもと違うドアを開けます。",
        "每把钥匙打开的门与平时不同。"),
    "court_portes_placard": trois(
        "The costume room door is shuffled too, and its key is hidden.",
        "衣装部屋のドアもシャッフルされ、カギは隠されます。",
        "服装间的门也会随机，钥匙会藏起来。"),
    # page Ma seed
    "seed_vue_objets": trois(
        "Find an item",
        "アイテムを探す",
        "查找物品"),
    "seed_vue_pieces": trois(
        "Check a room",
        "部屋を調べる",
        "检查房间"),
    "seed_vue_spoiler": trois(
        "Full spoiler",
        "すべてのネタバレ",
        "完整剧透"),
    "seed_chercher_objets": trois(
        "Search an item…",
        "アイテムを検索…",
        "搜索物品…"),
    "seed_chercher_pieces": trois(
        "Search a room…",
        "部屋を検索…",
        "搜索房间…"),
    "seed_chercher_spoiler": trois(
        "Search an item or a room…",
        "アイテムや部屋を検索…",
        "搜索物品或房间…"),
    "seed_note_objets": trois(
        "Stuck? See the area first, then the exact room if you still need it. Tick what you have found.",
        "行き詰まったら、まずエリア、必要なら正確な部屋を表示します。見つけたものにはチェックを入れましょう。",
        "卡关了？先看区域，需要时再看具体房间。找到的物品可以打勾。"),
    "seed_note_pieces": trois(
        "Open the area you are in and check a room. It only says whether something important is there, not what.",
        "今いるエリアを開いて部屋を調べます。重要なものがあるかどうかだけを表示します。",
        "打开你所在的区域并检查房间。只会告诉你是否有重要物品，不会说是什么。"),
    "seed_voile": trois(
        "The full spoiler shows every change in this seed.",
        "すべてのネタバレには、このシードの変更がすべて表示されます。",
        "完整剧透会显示该种子的所有改动。"),
    "seed_creer": trois(
        "Create a seed",
        "シードを作成",
        "创建种子"),
    "seed_autres": trois(
        "Other places",
        "その他の場所",
        "其他地点"),
    "seed_depart": trois(
        "Starting items",
        "開始時の持ち物",
        "初始物品"),
    "seed_options": trois(
        "Options",
        "オプション",
        "选项"),
    "seed_aucune_option": trois(
        "None",
        "なし",
        "无"),
    "seed_copiee": trois(
        "Seed number copied",
        "シード番号をコピーしました",
        "已复制种子编号"),
    "seed_tout": trois(
        "Everything",
        "すべて",
        "全部"),
    "seed_inchanges": trois(
        "Unchanged",
        "変更なし",
        "未改变"),
    "seed_masquer_trouves": trois(
        "Hide found items",
        "見つけたものを隠す",
        "隐藏已找到的物品"),
    "seed_effacer": trois(
        "Clear my progress",
        "記録を消去",
        "清除记录"),
    "seed_effacer_texte": trois(
        "This hides the revealed hints again and unticks the found items, for this seed only.",
        "このシードだけ、表示したヒントを再び隠し、チェックをすべて外します。",
        "仅针对此种子：重新隐藏已显示的提示，并取消所有勾选。"),
    "seed_rien_trouve": trois(
        "Nothing matches “{texte}”.",
        "「{texte}」に一致するものはありません。",
        "没有与“{texte}”匹配的结果。"),
    "seed_tous_trouves": trois(
        "Everything is found!",
        "すべて見つけました！",
        "全部找到了！"),
    "seed_trouves": trois(
        "{n} of {total} found",
        "{total} 個中 {n} 個発見",
        "已找到 {n}/{total}"),
    "seed_verifiees": trois(
        "{n} of {total} checked",
        "{total} 部屋中 {n} 部屋を確認",
        "已检查 {n}/{total}"),
    "seed_changements": trois(
        "Changes: {n}",
        "変更 {n} 件",
        "{n} 处改动"),
    "seed_voir_zone": trois(
        "Show area",
        "エリアを表示",
        "显示区域"),
    "seed_voir_piece": trois(
        "Show room",
        "部屋を表示",
        "显示房间"),
    "seed_verifier": trois(
        "Check",
        "調べる",
        "检查"),
    "soutien_titre": trois("Support the original creator", "原作者を支援する", "支持原作者"),
    "soutien_role": trois("Creator of the randomizer", "ランダマイザーの作者", "随机化器的作者"),
    "soutien_texte": trois(
        "The randomizer was created by Jojo / Michiyo. ViliHun609, who makes this Linux Edition, only improves their work.",
        "このランダマイザーを作ったのは Jojo / Michiyo です。Linux Edition を制作する ViliHun609 は、その作品を改良しているだけです。",
        "本随机化器由 Jojo / Michiyo 制作。制作此 Linux 版的 ViliHun609 只是在其作品的基础上进行改进。"),
    "soutien_don": trois(
        "If you enjoy it, please support its original creator. The button opens their own Ko-fi page: donations go to them, not to this fork.",
        "気に入ったら、ぜひ原作者を支援してください。ボタンを押すと原作者本人の Ko-fi ページが開きます。寄付はこのフォークではなく原作者に届きます。",
        "如果你喜欢它，请支持原作者。按钮会打开原作者本人的 Ko-fi 页面：捐款归原作者所有，与此分支无关。"),
    "module_titre": trois("A Python package is missing", "Python パッケージが不足しています", "缺少 Python 软件包"),
    "module_absent": trois(
        "The app needs “{nom}” to read its data, so it could not check your game. Your game folder is not the problem.\n\nInstall it, then start the app again:\nArch, CachyOS: sudo pacman -S python-{nom}\nDebian, Ubuntu: sudo apt install python3-{nom}\nFedora: sudo dnf install python3-{nom}",
        "データの読み込みに「{nom}」が必要なため、ゲームを確認できませんでした。ゲームフォルダーの問題ではありません。\n\nインストールしてから、アプリをもう一度起動してください：\nArch, CachyOS: sudo pacman -S python-{nom}\nDebian, Ubuntu: sudo apt install python3-{nom}\nFedora: sudo dnf install python3-{nom}",
        "应用需要“{nom}”来读取数据，因此无法检查你的游戏。问题不在游戏文件夹。\n\n请安装后重新启动应用：\nArch, CachyOS: sudo pacman -S python-{nom}\nDebian, Ubuntu: sudo apt install python3-{nom}\nFedora: sudo dnf install python3-{nom}"),
    # page Qualité de vie : une phrase par réglage, le texte complet derrière « Détails »
    "qdv_sous": trois(
        "Display settings, comfort and Discord.",
        "表示設定、快適機能、Discord。",
        "显示设置、便利功能和 Discord。"),
    "qdv_titre_portes": trois("Skip door animations", "ドアの演出をスキップ", "跳过开门动画"),
    "qdv_titre_curseur": trois("Hide the mouse cursor", "マウスカーソルを隠す", "隐藏鼠标指针"),
    "qdv_titre_intro": trois("Skip the introduction", "イントロをスキップ", "跳过开场剧情"),
    "qdv_titre_ouverture": trois("Skip logos and opening video", "ロゴと映像をスキップ", "跳过标志和开场视频"),
    "qdv_court_resolution": trois(
        "Your screen's own resolution gives the sharpest picture.",
        "画面本来の解像度が最もくっきり表示されます。",
        "使用屏幕本身的分辨率，画面最清晰。"),
    "qdv_court_frequence": trois(
        "How often the screen refreshes in full screen.",
        "フルスクリーン時の画面の更新回数です。",
        "全屏时屏幕的刷新频率。"),
    "qdv_court_mode": trois(
        "Borderless fills the screen and lets you switch windows instantly.",
        "ボーダーレスは画面いっぱいに表示され、ウィンドウをすぐに切り替えられます。",
        "无边框会铺满屏幕，并可即时切换窗口。"),
    "qdv_court_images": trois(
        "Higher looks smoother, but asks more of your computer.",
        "高いほど滑らかですが、パソコンの負荷も増えます。",
        "数值越高越流畅，但对电脑要求也越高。"),
    "qdv_court_images_plein": trois(
        "90 and 120 FPS are not available in full screen.",
        "90 / 120 FPS はフルスクリーンでは使えません。",
        "全屏时无法使用 90 / 120 帧。"),
    "qdv_court_vsync": trois(
        "Prevents tearing. Limits FPS to your screen's refresh rate.",
        "画面のずれを防ぎます。FPS は画面のリフレッシュレートまでになります。",
        "防止画面撕裂。帧率不会超过屏幕刷新率。"),
    "qdv_court_DoorSkip": trois(
        "Doors open without their animation.",
        "ドアがアニメーションなしで開きます。",
        "开门时不播放动画。"),
    "qdv_court_CurseurCache": trois(
        "It disappears after 2 seconds without moving the mouse.",
        "マウスを 2 秒動かさないと消えます。",
        "2 秒不移动鼠标后指针会消失。"),
    "qdv_court_PasserIntro": trois(
        "New games skip the first story scenes in the mansion.",
        "ニューゲーム時、洋館の最初のイベントシーンを省きます。",
        "新游戏会跳过洋馆中最初的剧情场景。"),
    "qdv_court_PasserOuverture": trois(
        "The game starts straight on the title screen.",
        "起動するとすぐにタイトル画面になります。",
        "启动后直接进入标题画面。"),
    "qdv_court_Discord": trois(
        "Your profile shows what you are playing.",
        "プロフィールにプレイ中の内容を表示します。",
        "个人资料会显示你正在玩的内容。"),
    "qdv_court_DiscordSeed": trois(
        "Others could use it to see where your items are.",
        "他の人がアイテムの場所を調べられるようになります。",
        "别人可以用它查看你的物品位置。"),
    "qdv_etait": trois("was {valeur}", "変更前：{valeur}", "原为 {valeur}"),
    "qdv_etait_oui": trois("on", "オン", "开"),
    "qdv_etait_non": trois("off", "オフ", "关"),
    "qdv_a_enregistrer": trois(
        "Unsaved changes",
        "未保存の変更があります",
        "有未保存的更改"),
    "qdv_rien_a_enregistrer": trois(
        "No unsaved changes",
        "未保存の変更はありません",
        "没有未保存的更改"),
    "qdv_annuler_modifs": trois(
        "Undo changes",
        "変更を元に戻す",
        "撤销更改"),
    "qdv_ou_enregistre": trois(
        "The display settings are saved in the game's own settings file, only when you click Save. The first time, a copy of the original file is kept next to it.\n{chemin}",
        "表示設定は「保存」を押したときだけ、ゲームの設定ファイルに保存されます。初回は、元のファイルのコピーを同じ場所に残します。\n{chemin}",
        "显示设置只在点击“保存”时写入游戏自己的设置文件。首次保存时，会在旁边保留一份原文件的副本。\n{chemin}"),
    "qdv_enregistre_court": trois(
        "Saved",
        "保存しました",
        "已保存"),
    "qdv_sans_dll": trois(
        "Comfort options and Discord need the randomizer DLL, which is not installed.",
        "快適機能と Discord には、ランダマイザー DLL が必要です（未インストール）。",
        "便利功能和 Discord 需要随机器 DLL，目前尚未安装。"),
    "qdv_verrou": trois(
        "The game is running, so these settings are locked. Close the game to change them.",
        "ゲームが起動中のため、設定はロックされています。変更するにはゲームを終了してください。",
        "游戏正在运行，设置已锁定。请关闭游戏后再更改。"),
    "qdv_aller_accueil": trois(
        "Go to Home",
        "ホームへ",
        "前往主页"),
    "langue": ("Langue", "Language", "言語", "Idioma", "Idioma", "Язык", "语言", "Sprache", "Lingua"),
}

LANGUES = textes.LANGUES
ORDRE = textes.ORDRE


def tr(cle, langue, **valeurs):
    """Texte de la clé : d'abord les textes du prototype, puis ceux de l'appli (textes.py)."""
    if cle in NOUVEAUX:
        i = ORDRE.index(langue) if langue in ORDRE else 1
        texte = NOUVEAUX[cle][i]
        return texte.format(**valeurs) if valeurs else texte
    return textes.tr(cle, langue, **valeurs)


def sans_pastille(texte):
    """Les badges de textes.py commencent par « ●  » : le prototype dessine ses propres pastilles."""
    return texte.lstrip("●").strip()
