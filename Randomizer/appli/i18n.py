"""Traductions : toutes celles de textes.py (lues, jamais modifiées) + les quelques textes propres à l'appli.

Ordre des langues : celui de textes.ORDRE (fr, en, ja, es, pt, ru, zh, de, it)."""
import textes


def trois(en, ja, zh):
    """Texte de la Linux Edition, dans les seules langues proposées (anglais, japonais, chinois)."""
    return tuple({"ja": ja, "zh": zh}.get(code, en) for code in textes.ORDRE)


# Textes nouveaux du prototype (9 langues, même ordre que textes.ORDRE)
NOUVEAUX = {
    "nav_accueil": ("Accueil", "Home", "ホーム", "Inicio", "Início", "Главная", "主页", "Start", "Home"),
    "nav_seed": ("Ma seed", "My seed", "マイシード", "Mi seed", "A minha seed", "Мой сид", "我的种子", "Mein Seed",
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
                      "A verificar o jogo…", "Проверка игры…", "正在检查游戏…", "Spiel wird geprüft…",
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
    "resume": ("Votre seed", "Your seed", "あなたのシード", "Tu seed", "A tua seed", "Ваш сид", "你的种子", "Dein Seed",
               "Il tuo seed"),
    "install_jeu_lance": ("Le jeu est lancé : ferme-le avant d'installer quoi que ce soit dans son dossier.",
                          "The game is running: close it before installing anything in its folder.",
                          "ゲームが起動中です。フォルダーに何かを導入する前に閉じてください。",
                          "El juego está abierto: ciérralo antes de instalar nada en su carpeta.",
                          "O jogo está aberto: fecha-o antes de instalar algo na pasta dele.",
                          "Игра запущена: закройте её, прежде чем что-либо устанавливать в её папку.",
                          "游戏正在运行：请先关闭游戏，再向其文件夹安装任何内容。",
                          "Das Spiel läuft: Schließe es, bevor du etwas in seinem Ordner installierst.",
                          "Il gioco è avviato: chiudilo prima di installare qualcosa nella sua cartella."),
    "jeu_tourne": ("Jeu en cours", "Game running", "ゲーム実行中", "Juego en curso", "Jogo em execução",
                   "Игра запущена", "游戏运行中", "Spiel läuft", "Gioco in corso"),
    "journal": ("Journal", "Log", "ログ", "Registro", "Registo", "Журнал", "日志", "Protokoll", "Registro"),
    "credits": ("Crédits", "Credits", "クレジット", "Créditos", "Créditos", "Авторы", "致谢", "Mitwirkende", "Crediti"),
    "role_nico": ("Bêta-test, relevés des objets et relevés complets de Chris et Jill en Expert · aide aux relevés des ennemis · beaucoup d'idées de fonctions et de conseils sur le design de l'appli\nIdée de Chris qui tire au lance-roquettes sur le traîneau de Noël",
                  "Beta testing, item surveys and full surveys of Chris and Jill on Expert · help with the enemy surveys · many feature ideas and much advice on the app's design\nIdea of Chris firing the rocket launcher at Santa's sleigh",
                  "ベータテスト、アイテム調査、クリスとジル（エキスパート）の全調査・敵の調査への協力・多くの機能の提案とアプリのデザインへの助言\nサンタのそりをロケットランチャーで撃つクリスのアイデア",
                  "Pruebas beta, registro de objetos y registro completo de Chris y Jill en Experto · ayuda con el registro de enemigos · muchas ideas de funciones y consejos sobre el diseño de la aplicación\nIdea de Chris disparando el lanzacohetes al trineo de Navidad",
                  "Testes beta, levantamento dos itens e levantamentos completos de Chris e Jill no Especialista · ajuda no levantamento dos inimigos · muitas ideias de funções e conselhos sobre o design da aplicação\nIdeia do Chris a disparar o lança-foguetes no trenó de Natal",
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
                   "Testes beta, levantamento dos itens e levantamentos completos de Jill no Muito fácil e Normal, e de Chris no Normal · ajuda no levantamento dos inimigos · muitas ideias de funções e conselhos sobre o design da aplicação",
                   "Бета-тестирование, сбор предметов и полный обход за Джилл на «Очень легко» и «Нормально» и за Криса на «Нормально» · помощь в сборе данных о врагах · много идей новых функций и советов по дизайну приложения",
                   "测试、物品记录及吉尔“非常简单”和“普通”、克里斯“普通”难度的完整记录 · 协助记录敌人 · 提出许多功能创意和应用设计建议",
                   "Betatest, Erfassung der Gegenstände und vollständige Erfassung von Jill auf Sehr leicht und Normal sowie Chris auf Normal · Hilfe bei der Erfassung der Gegner · viele Ideen für Funktionen und Ratschläge zum Design der App",
                   "Beta test, rilevamento degli oggetti e rilevamenti completi di Jill in Molto facile e Normale, e di Chris in Normale · aiuto nel rilevamento dei nemici · molte idee per le funzioni e consigli sul design dell'app"),
    "role_bana": ("Création du logo\nIdée du danseur d'Halloween\nDébogage d'Archipelago",
                  "Logo design\nIdea for the Halloween dancer\nArchipelago debugging",
                  "ロゴ制作\nハロウィンのダンサーの発案\nArchipelago のデバッグ",
                  "Creación del logotipo\nIdea del bailarín de Halloween\nDepuración de Archipelago",
                  "Criação do logótipo\nIdeia do dançarino de Halloween\nDepuração do Archipelago",
                  "Создание логотипа\nИдея танцора на Хэллоуин\nОтладка Archipelago",
                  "标志设计\n万圣节舞者的创意\nArchipelago 调试",
                  "Gestaltung des Logos\nIdee für den Halloween-Tänzer\nFehlersuche bei Archipelago",
                  "Creazione del logo\nIdea del ballerino di Halloween\nDebug di Archipelago"),
    "role_arver": ("Test et relevés complets de Chris en Très facile et Jill en Facile", "Testing and full surveys of Chris on Very Easy and Jill on Easy",
                   "テスト、クリス（ベリーイージー）とジル（イージー）の全調査", "Pruebas y registro completo de Chris en Muy fácil y Jill en Fácil",
                   "Testes e levantamentos completos de Chris no Muito fácil e Jill no Fácil", "Тесты и полный обход за Криса на «Очень легко» и Джилл на «Легко»",
                   "测试及克里斯“非常简单”和吉尔“简单”难度的完整记录", "Tests und vollständige Erfassung von Chris auf Sehr leicht und Jill auf Leicht",
                   "Test e rilevamenti completi di Chris in Molto facile e Jill in Facile"),
    "maj_installer": ("Mettre à jour", "Update", "アップデート", "Actualizar", "Atualizar", "Обновить", "更新",
                      "Aktualisieren", "Aggiorna"),
    "aucun_prereglage": ("Aucun préréglage", "No preset", "プリセットなし", "Sin ajuste rápido", "Sem predefinição",
                         "Без пресета", "无预设", "Keine Vorlage", "Nessuna preimpostazione"),
    "carte_armes_malle": trois("Weapons & items", "武器とアイテム", "武器与物品"),
    "prereglage_enregistrer": ("+ Enregistrer mes options…", "+ Save my options…", "＋ 現在の設定を保存…",
                               "+ Guardar mis opciones…", "+ Guardar as minhas opções…", "+ Сохранить мои настройки…",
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
        "Dá um nome a esta predefinição. Ela guarda todas as opções marcadas, incluindo as listas "
        "de armas, chaves e itens de enigma (não a personagem nem a dificuldade).",
        "Назовите этот пресет. Он запомнит все отмеченные опции, включая списки оружия, ключей и предметов для "
        "головоломок (но не персонажа и сложность).",
        "为此预设命名。它会记住所有勾选的选项，包括武器、钥匙和解谜道具列表（不含角色和难度）。",
        "Gib dieser Vorlage einen Namen. Sie merkt sich alle angehakten Optionen samt Waffen-, Schlüssel- und "
        "Rätselobjektlisten (nicht Figur und Schwierigkeit).",
        "Dai un nome a questa preimpostazione. Ricorderà tutte le opzioni spuntate, comprese le liste di armi, "
        "chiavi e oggetti degli enigmi (non il personaggio né la difficoltà)."),
    "prereglage_enregistre": ("Préréglage « {nom} » enregistré", "Preset \"{nom}\" saved", "プリセット「{nom}」を保存しました",
                              "Ajuste «{nom}» guardado", "Predefinição \"{nom}\" guardada", "Пресет «{nom}» сохранён",
                              "预设“{nom}”已保存", "Vorlage „{nom}“ gespeichert", "Preimpostazione «{nom}» salvata"),
    "prereglage_supprimer": ("Supprimer ce préréglage", "Delete this preset", "このプリセットを削除",
                             "Eliminar este ajuste", "Eliminar esta predefinição", "Удалить этот пресет", "删除此预设",
                             "Diese Vorlage löschen", "Elimina questa preimpostazione"),
    "prereglage_supprimer_texte": (
        "Supprimer le préréglage « {nom} » ? Les options cochées en ce moment ne changent pas.",
        "Delete the preset \"{nom}\"? The options ticked right now stay as they are.",
        "プリセット「{nom}」を削除しますか？現在チェックしているオプションは変わりません。",
        "¿Eliminar el ajuste «{nom}»? Las opciones marcadas ahora no cambian.",
        "Eliminar a predefinição \"{nom}\"? As opções marcadas agora não mudam.",
        "Удалить пресет «{nom}»? Отмеченные сейчас опции не изменятся.",
        "删除预设“{nom}”？当前勾选的选项保持不变。",
        "Vorlage „{nom}“ löschen? Die gerade angehakten Optionen bleiben, wie sie sind.",
        "Eliminare la preimpostazione «{nom}»? Le opzioni spuntate ora restano come sono."),
    "enregistrer": ("Enregistrer", "Save", "保存", "Guardar", "Guardar", "Сохранить", "保存", "Speichern", "Salva"),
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
        "Full screen only has 30 and 60 FPS.",
        "フルスクリーンでは 30 / 60 FPS のみ使えます。",
        "全屏时只能使用 30 / 60 帧。"),
    "qdv_court_images_essai": trois(
        "Above 120 FPS is still being tested: the game may have bugs.",
        "120 FPS 超はテスト中です。不具合が起きることがあります。",
        "超过 120 帧仍在测试中，游戏可能出现问题。"),
    "info_fusionfix": trois(
        "FusionFix (ThirteenAG and contributors): the way to go above 120 FPS.",
        "FusionFix（ThirteenAG と協力者）：120 FPS を超える方法。",
        "FusionFix（ThirteenAG 及贡献者）：突破 120 帧的方法。"),
    "qdv_detail_images": trois(
        "The game itself has 30, 60 and 120 FPS. The randomizer adds the others, so they need its DLL.\n\n"
        "Vertical sync keeps the game at or below your screen's refresh rate. A value that fits this rate looks the most even: "
        "for example 72 or 144 on a 144 Hz screen, or 90 on the Steam Deck OLED.",
        "ゲーム本来の設定は 30・60・120 FPS です。ほかの値はランダマイザーが追加するため、DLL が必要です。\n\n"
        "垂直同期がオンのときは、画面のリフレッシュレートを超えません。リフレッシュレートに合う値がいちばん滑らかです。"
        "例：144 Hz の画面なら 72 か 144、Steam Deck OLED なら 90。",
        "游戏本身只有 30、60 和 120 帧。其他数值由随机器添加，需要安装 DLL。\n\n"
        "开启垂直同步时，帧数不会超过屏幕刷新率。与刷新率相配的数值最均匀，例如 144 Hz 屏幕用 72 或 144，Steam Deck OLED 用 90。"),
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
    "carte_interface": trois("In-game menu and tracker", "ゲーム内メニューとトラッカー", "游戏内菜单和追踪器"),
    "interface_activer": trois("Show the menu and tracker in the game", "ゲーム内にメニューとトラッカーを表示", "在游戏中显示菜单和追踪器"),
    "qdv_court_MenuJeu": trois(
        "Press {touche} in the game to choose what you see.",
        "ゲーム中に {touche} を押すと、表示内容を選べます。",
        "在游戏中按 {touche} 选择要显示的内容。"),
    "touche_menu": trois("Key that opens the menu", "メニューを開くキー", "打开菜单的按键"),
    "qdv_court_touche_menu": trois("Choose one that the game does not use.", "ゲームで使わないキーを選んでください。", "请选择游戏未使用的按键。"),
    "touche_tracker": trois("Key that hides or shows the tracker", "トラッカーの表示・非表示キー", "隐藏或显示追踪器的按键"),
    "qdv_court_touche_tracker": trois("Click the button, then press the new key.", "ボタンを押してから、新しいキーを押してください。", "点击按钮，然后按下新按键。"),
    "touche_prise": trois(
        "This key is already used for something else. Choose another one.",
        "このキーはすでに使われています。別のキーを選んでください。",
        "此按键已有其他用途，请选择其他按键。"),
    "touche_refusee": trois(
        "This key cannot be used here: choose a letter, a number, F1 to F12, Insert, Delete, Home or End.",
        "このキーは使えません。文字、数字、F1～F12、Insert、Delete、Home、End から選んでください。",
        "此处不能使用该按键：请选择字母、数字、F1 至 F12、Insert、Delete、Home 或 End。"),
    "alerte_alpha_titre": trois("{nom}: still being tested", "{nom}：テスト中", "{nom}：仍在测试中"),
    "alerte_alpha": trois(
        "This feature has not been tested enough yet. The game may crash, or your run may get stuck.\n\nIf you try it, start a new game and keep several saves.",
        "この機能はまだ十分にテストされていません。ゲームが強制終了したり、進行できなくなったりすることがあります。\n\n試す場合はニューゲームで始め、セーブデータを複数残してください。",
        "此功能尚未经过充分测试。游戏可能崩溃，进度也可能卡住。\n\n如果要尝试，请开始新游戏并保留多个存档。"),
    "alerte_alpha_oui": trois("I understand, continue", "理解して続ける", "我已了解，继续"),
    "alerte_alpha_non": trois("Go back", "戻る", "返回"),
    "alerte_alpha_plus": trois("Don't show this message again", "このメッセージを今後表示しない", "不再显示此消息"),
    "interface_note": trois(
        "It can show the items left on the game's map, the keys and weapons you have found, and a small plan of the room. On a controller: LB + RB + Start. The game does not pause behind the menu. When this is off, nothing is shown, not even Archipelago messages.",
        "マップに残っているアイテム、入手した鍵と武器、部屋の見取り図を表示できます。コントローラーでは LB + RB + Start。メニュー中もゲームは止まりません。オフにすると、Archipelago のメッセージも含めて何も表示されません。",
        "可显示地图上剩余的物品、已找到的钥匙和武器，以及房间的小平面图。手柄请按 LB + RB + Start。打开菜单时游戏不会暂停。关闭后不显示任何内容，包括 Archipelago 消息。"),
    "qdv_court_Discord": trois(
        "Your profile shows what you are playing.",
        "プロフィールにプレイ中の内容を表示します。",
        "个人资料会显示你正在玩的内容。"),
    "qdv_court_Discord_linux": trois(
        "Shows what you are playing, only while this app is open.",
        "プレイ中の内容を表示します（このアプリを開いている間のみ）。",
        "显示你正在玩的内容，仅在本应用打开时有效。"),
    "discord_note_linux": trois(
        "On Linux, the game cannot reach Discord by itself: this app passes it on. If you close the app, it disappears from your profile.",
        "Linuxでは、ゲームから直接Discordに接続できないため、このアプリが中継します。アプリを閉じると、プロフィールから消えます。",
        "在 Linux 上，游戏无法直接连接 Discord，由本应用转发。关闭本应用后，个人资料中就不再显示。"),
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
    # page Archipelago (ViliHun609, 24/12/2026)
    "apn_onglet_preparer": trois(
        "Set up",
        "準備",
        "准备"),
    "apn_intro": trois(
        "Play with other people, each on their own game: your items can be in their games, and theirs in yours.",
        "ほかの人と、それぞれ自分のゲームで一緒に遊べます。あなたのアイテムが相手のゲームに、相手のアイテムがあなたのゲームに入ります。",
        "与其他人一起玩，每人玩自己的游戏：你的物品可能在他们的游戏里，他们的物品也可能在你的游戏里。"),
    "apn_inactif": trois(
        "Follow the steps below",
        "下の手順に沿って進めてください",
        "请按下面的步骤操作"),
    "apn_monde": trois(
        "World file",
        "ワールドファイル",
        "世界文件"),
    "apn_monde_hote": trois(
        "only for the host",
        "ホストのみ",
        "仅限房主"),
    "apn_monde_court": trois(
        "The host is the person who creates the game in Archipelago. If that is not you, skip this step.",
        "ホストとは、Archipelago でゲームを作成する人です。あなたがホストでなければ、この手順は不要です。",
        "房主是在 Archipelago 中创建游戏的人。如果不是你，请跳过这一步。"),
    "apn_monde_detail": trois(
        "The world file (.apworld) teaches Archipelago the items and places of Resident Evil. The button copies it into Archipelago, version 0.6.8 or newer. Restart the Archipelago Launcher afterwards.\n\nTo create the game: put every player's .yaml file in Archipelago's Players folder, then click Generate in the Launcher. Upload the file from the output folder to archipelago.gg (Host Game), and give the address to the others.",
        "ワールドファイル（.apworld）は、バイオハザードのアイテムと場所を Archipelago に教えるものです。ボタンを押すと Archipelago（0.6.8 以降）にコピーされます。その後、Archipelago Launcher を再起動してください。\n\nゲームの作成：全員の .yaml ファイルを Archipelago の Players フォルダーに入れ、Launcher で Generate を押します。output フォルダーのファイルを archipelago.gg（Host Game）にアップロードし、アドレスをほかのプレイヤーに伝えてください。",
        "世界文件（.apworld）让 Archipelago 认识《生化危机》的物品和地点。点击按钮会把它复制到 Archipelago（0.6.8 或更新版本）。之后请重启 Archipelago Launcher。\n\n创建游戏：把所有玩家的 .yaml 文件放进 Archipelago 的 Players 文件夹，然后在 Launcher 中点击 Generate。把 output 文件夹中的文件上传到 archipelago.gg（Host Game），再把地址告诉其他玩家。"),
    "apn_monde_ok": trois(
        "Installed",
        "インストール済み",
        "已安装"),
    "apn_monde_absent": trois(
        "Not installed yet",
        "未インストール",
        "尚未安装"),
    "apn_monde_ancien": trois(
        "Update needed",
        "更新が必要です",
        "需要更新"),
    "apn_monde_introuvable": trois(
        "Archipelago not found",
        "Archipelago が見つかりません",
        "未找到 Archipelago"),
    "apn_monde_sans": trois(
        "Archipelago is not on this computer. You can save the file and give it to the host.",
        "このパソコンに Archipelago がありません。ファイルを保存してホストに渡せます。",
        "这台电脑上没有 Archipelago。你可以保存文件并交给房主。"),
    "apn_monde_fichier": trois(
        "Save the world file",
        "ワールドファイルを保存",
        "保存世界文件"),
    "apn_monde_installe": trois(
        "World installed. Restart the Archipelago Launcher if it was open.",
        "ワールドをインストールしました。Archipelago Launcher が開いていた場合は再起動してください。",
        "世界已安装。如果 Archipelago Launcher 已打开，请重启它。"),
    "apn_monde_enregistre": trois(
        "World file saved.",
        "ワールドファイルを保存しました。",
        "世界文件已保存。"),
    "apn_monde_refuse": trois(
        "Could not write into the Archipelago folder.",
        "Archipelago のフォルダーに書き込めませんでした。",
        "无法写入 Archipelago 文件夹。"),
    "apn_yaml": trois(
        "Your options file",
        "あなたのオプションファイル",
        "你的选项文件"),
    "apn_yaml_court": trois(
        "Tells Archipelago who you are and how you want to play. Create it, then send it to the host.",
        "あなたの名前と遊び方を Archipelago に伝えるファイルです。作成したら、ホストに送ってください。",
        "告诉 Archipelago 你是谁、想怎么玩。创建后请发送给房主。"),
    "apn_yaml_detail": trois(
        "This is the .yaml file. It contains your player name, character, difficulty and options. If you change it later, send it again before the host creates the game.",
        ".yaml ファイルのことです。プレイヤー名、キャラクター、難易度、オプションが入ります。後で変更した場合は、ホストがゲームを作成する前に、もう一度送ってください。",
        "即 .yaml 文件。其中包含你的玩家名、角色、难度和选项。如果之后有更改，请在房主创建游戏之前重新发送。"),
    "apn_nom": trois(
        "Your player name",
        "プレイヤー名",
        "你的玩家名"),
    "apn_nom_vide": trois(
        "Enter your player name.",
        "プレイヤー名を入力してください。",
        "请输入玩家名。"),
    "apn_deathlink": trois(
        "When one player dies, everyone dies.",
        "誰かが死ぬと、全員が死にます。",
        "一人死亡，全员死亡。"),
    "apn_yaml_a_part": trois(
        "Your name, character and options are chosen in their own window. Solo mode keeps its own choices.",
        "名前、キャラクター、オプションは専用のウィンドウで選びます。ソロモードの設定は変わりません。",
        "玩家名、角色和选项在单独的窗口中选择，不影响单人模式的设置。"),
    "apn_yaml_ok": trois(
        "Created",
        "作成済み",
        "已创建"),
    "apn_yaml_absent": trois(
        "Not created yet",
        "未作成",
        "尚未创建"),
    "apn_yaml_creer": trois(
        "Create my file",
        "ファイルを作成",
        "创建我的文件"),
    "apn_yaml_modifier": trois(
        "Change my file",
        "ファイルを変更",
        "修改我的文件"),
    "apn_yaml_montrer": trois(
        "Show the file",
        "ファイルを表示",
        "显示文件"),
    "apn_yaml_fait": trois(
        "File created. Send it to the host.",
        "ファイルを作成しました。ホストに送ってください。",
        "文件已创建。请发送给房主。"),
    "apn_connexion": trois(
        "Connection",
        "接続",
        "连接"),
    "apn_connexion_court": trois(
        "Once the game is created, the host gives you the server address. Enter it and click Enable.",
        "ゲームが作成されると、ホストからサーバーのアドレスが届きます。入力して「有効化」を押してください。",
        "游戏创建后，房主会给你服务器地址。输入后点击“启用”。"),
    "apn_connexion_detail": trois(
        "Enable connects once, puts the Archipelago seed in the game and remembers the connection. After that you do not need this app: a small program without a window connects each time the game starts, and stops with it.\n\nIf the address changes, you can also enter the new one in the game: open the in-game menu, page Archipelago.",
        "「有効化」を押すと一度接続し、Archipelago のシードをゲームに入れて接続情報を記憶します。その後このアプリは不要です。ウィンドウのない小さなプログラムがゲームと一緒に起動して接続し、ゲームと一緒に終了します。\n\nアドレスが変わったときは、ゲーム内メニューの Archipelago ページでも入力できます。",
        "点击“启用”会连接一次，把 Archipelago 种子放入游戏并记住连接信息。之后不再需要本应用：一个没有窗口的小程序会随游戏启动并连接，也随游戏关闭。\n\n如果地址变了，也可以在游戏内菜单的 Archipelago 页面输入新地址。"),
    "apn_serveur_vide": trois(
        "Enter the server address the host gave you.",
        "ホストから届いたサーバーのアドレスを入力してください。",
        "请输入房主给你的服务器地址。"),
    "apn_verrou": trois(
        "Name, server and password are locked while Archipelago is enabled.",
        "Archipelago が有効な間は、名前、サーバー、パスワードを変更できません。",
        "启用 Archipelago 时，名称、服务器和密码会被锁定。"),
    "apn_desactive": trois(
        "Disabled. To play alone again, generate and install a normal seed.",
        "無効にしました。また一人で遊ぶには、通常のシードを生成してインストールしてください。",
        "已停用。要重新单人游玩，请生成并安装普通种子。"),
    "apn_sans_dll": trois(
        "Install the randomizer DLL on the Home page first.",
        "先に「ホーム」ページでランダマイザー DLL をインストールしてください。",
        "请先在主页安装随机器 DLL。"),
    "apn_injoignable": trois(
        "The server did not answer. Check the address and that the host's game is running.",
        "サーバーから応答がありません。アドレスと、ホストのゲームが動いているかを確認してください。",
        "服务器没有响应。请检查地址，并确认房主的游戏正在运行。"),
    "apn_refus_nom": trois(
        "No player has this name in the host's game. Capital letters count.",
        "ホストのゲームにこの名前のプレイヤーはいません。大文字と小文字は区別されます。",
        "房主的游戏中没有这个名字的玩家。请注意大小写。"),
    "apn_refus_mdp": trois(
        "Wrong password.",
        "パスワードが違います。",
        "密码错误。"),
    "apn_refus_jeu": trois(
        "In the host's game, this name plays something other than Resident Evil.",
        "ホストのゲームでは、この名前のプレイヤーはバイオハザード以外のゲームを遊んでいます。",
        "在房主的游戏中，这个名字玩的不是《生化危机》。"),
    "apn_refus_version": trois(
        "The host's Archipelago version does not match this app. Both should be up to date.",
        "ホストの Archipelago のバージョンがこのアプリと合いません。両方を最新にしてください。",
        "房主的 Archipelago 版本与本应用不匹配。请将两者都更新到最新。"),
    "apn_remplacer_titre": trois(
        "Replace your seed?",
        "シードを置き換えますか？",
        "要替换你的种子吗？"),
    "apn_remplacer": trois(
        "The Archipelago seed will take the place of seed {graine} in the game. To get that one back later, generate it again with the same number and options.",
        "Archipelago のシードが、ゲーム内のシード {graine} と置き換わります。後で元に戻すには、同じ番号とオプションでもう一度生成してください。",
        "Archipelago 种子将取代游戏中的种子 {graine}。以后要恢复它，请用相同的编号和选项重新生成。"),
    "apn_active": trois(
        "Archipelago is ready. Start the game and begin a new game.",
        "Archipelago の準備ができました。ゲームを起動してニューゲームを始めてください。",
        "Archipelago 已就绪。启动游戏并开始新游戏。"),
    "apn_active_reste": trois(
        "Enabled. One step left: the Steam launch option.",
        "有効になりました。残りは Steam の起動オプションだけです。",
        "已启用。还差一步：Steam 启动选项。"),
    "apn_lancement": trois(
        "Steam launch option",
        "Steam の起動オプション",
        "Steam 启动选项"),
    "apn_lancement_court": trois(
        "In Steam: right-click the game, Properties, General. Paste this line in place of the one from Home.",
        "Steam でゲームを右クリックし、「プロパティ」→「一般」を開きます。「ホーム」のオプションの代わりに、この行を貼り付けてください。",
        "在 Steam 中右键点击游戏，选择“属性”→“通用”。粘贴这一行，替换主页上的那一行。"),
    "apn_lancement_detail": trois(
        "It does the same as the line from Home, and also starts the program that connects you to Archipelago. You can leave it there when you play alone: that program then closes at once. Steam sometimes saves a change only when it closes.",
        "「ホーム」の行と同じ働きに加えて、Archipelago に接続するプログラムも起動します。一人で遊ぶときもそのままで大丈夫です（プログラムはすぐに終了します）。Steam は、終了するまで変更を保存しないことがあります。",
        "作用与主页上的那一行相同，并且会启动连接 Archipelago 的程序。单人游玩时可以保留它：该程序会立即关闭。Steam 有时只在关闭时才保存更改。"),
    "apn_etat_en_jeu": trois(
        "Connected, game running",
        "接続中（ゲーム起動中）",
        "已连接，游戏运行中"),
    "apn_etat_reste": trois(
        "Enabled, one step left",
        "有効（残り 1 ステップ）",
        "已启用，还差一步"),
    "apn_vide_titre": trois(
        "No Archipelago game yet",
        "Archipelago のゲームはまだありません",
        "还没有 Archipelago 游戏"),
    "apn_vide": trois(
        "Once Archipelago is enabled, you will see your progress, the other players and the latest items here.",
        "Archipelago を有効にすると、進み具合、ほかのプレイヤー、最近のアイテムがここに表示されます。",
        "启用 Archipelago 后，这里会显示你的进度、其他玩家和最近的物品。"),
    "apn_vide_bouton": trois(
        "Go to Set up",
        "準備へ",
        "前往准备"),
    "apn_ta_partie": trois(
        "Your game",
        "あなたのゲーム",
        "你的游戏"),
    "apn_en_ligne": trois(
        "Connected",
        "接続中",
        "已连接"),
    "apn_reconnexion": trois(
        "Reconnecting",
        "再接続中",
        "正在重新连接"),
    "apn_hors_ligne": trois(
        "Game not running",
        "ゲーム未起動",
        "游戏未运行"),
    "apn_aide_en_ligne": trois(
        "This page follows your game by itself.",
        "このページはゲームの状況を自動で表示します。",
        "此页面会自动跟踪你的游戏。"),
    "apn_aide_hors_ligne": trois(
        "Start the game to connect. Items sent to you in the meantime are not lost.",
        "ゲームを起動すると接続します。その間に送られたアイテムも失われません。",
        "启动游戏即可连接。期间发送给你的物品不会丢失。"),
    "apn_trouves": trois(
        "{n} of {total} places checked",
        "{total} か所中 {n} か所を確認済み",
        "已检查 {n} / {total} 个地点"),
    "apn_pas_encore": trois(
        "Your progress will appear after the next game start.",
        "進み具合は、次にゲームを起動すると表示されます。",
        "下次启动游戏后会显示你的进度。"),
    "apn_joueurs": trois(
        "Players ({n})",
        "プレイヤー（{n}）",
        "玩家（{n}）"),
    "apn_toi": trois(
        "you",
        "あなた",
        "你"),
    "apn_derniers": trois(
        "Latest items",
        "最近のアイテム",
        "最近的物品"),
    "apn_aucun_objet": trois(
        "Nothing yet. Items you send, receive or find will be listed here.",
        "まだありません。送ったアイテム、受け取ったアイテム、見つけたアイテムがここに表示されます。",
        "暂无。你发送、收到或找到的物品会列在这里。"),
    "apn_sens_recu": trois(
        "Received",
        "受取",
        "收到"),
    "apn_sens_envoye": trois(
        "Sent",
        "送付",
        "发送"),
    "apn_sens_trouve": trois(
        "Found",
        "発見",
        "找到"),
    "apn_de": trois(
        "from {qui}",
        "{qui} から",
        "来自 {qui}"),
    "apn_a": trois(
        "to {qui}",
        "{qui} へ",
        "给 {qui}"),
    "apn_malle_court": trois(
        "Items from other players arrive in the item box. You can open it from anywhere until you find a real one.",
        "ほかのプレイヤーからのアイテムはアイテムボックスに届きます。本物のアイテムボックスを見つけるまでは、どこからでも開けます。",
        "其他玩家的物品会送到物品箱。在找到真正的物品箱之前，你可以在任何地方打开它。"),
    "apn_touche_court": trois(
        "Click the button, then press the new key.",
        "ボタンを押してから、新しいキーを押してください。",
        "点击按钮，然后按下新按键。"),
    "apn_manette_court": trois(
        "One button, or two pressed together.",
        "ボタン 1 つ、または 2 つの同時押し。",
        "一个按钮，或同时按下两个按钮。"),
    "apn_touche_attente": trois(
        "Press a key… (Esc: cancel)",
        "キーを押してください…（Esc：中止）",
        "请按键…（Esc：取消）"),
    "apn_malle_quand": trois(
        "When it works",
        "使えるとき",
        "何时可用"),
    "apn_malle_quand_court": trois(
        "From your first received item until you enter a room with a real item box.",
        "最初のアイテムを受け取ってから、本物のアイテムボックスがある部屋に入るまで。",
        "从收到第一个物品起，直到进入有真正物品箱的房间为止。"),
    "apn_point_objets": trois(
        "Archipelago items",
        "Archipelago アイテム",
        "Archipelago 物品"),
    "apn_point_objets_court": trois(
        "Other players' items look like the Archipelago logo.",
        "ほかのプレイヤーのアイテムは Archipelago のロゴの形をしています。",
        "其他玩家的物品显示为 Archipelago 标志。"),
    "apn_point_messages": trois(
        "Messages",
        "メッセージ",
        "消息"),
    "apn_point_messages_court": trois(
        "The top-left corner shows what you send and receive.",
        "画面の左上に、送ったものと受け取ったものが表示されます。",
        "屏幕左上角会显示你发送和收到的物品。"),
    "apn_point_recus": trois(
        "Received items",
        "受け取ったアイテム",
        "收到的物品"),
    "apn_point_recus_court": trois(
        "They arrive in the item box, or in your inventory if it is full.",
        "アイテムボックスに届きます。いっぱいのときは持ち物に入ります。",
        "会送到物品箱；如果已满，则放入随身物品栏。"),
    "apn_point_defense": trois(
        "Defense items",
        "防御アイテム",
        "防御物品"),
    "apn_point_defense_court": trois(
        "Daggers, flash grenades and batteries go straight to your defense items.",
        "ダガー、閃光手榴弾、バッテリーは、そのまま防御アイテムに入ります。",
        "匕首、闪光手榴弹和电池会直接放入防御物品。"),
    "apn_point_cles": trois(
        "Keys and puzzle items",
        "鍵と謎解きアイテム",
        "钥匙和解谜物品"),
    "apn_point_cles_court": trois(
        "They can be in another player's game, but yours can always be finished.",
        "ほかのプレイヤーのゲームにあることもありますが、必ずクリアできます。",
        "它们可能在其他玩家的游戏里，但你的游戏始终可以通关。"),
    "apn_point_fin": trois(
        "Goal",
        "ゴール",
        "目标"),
    "apn_point_fin_court": trois(
        "Reaching the ending tells the server that you are done.",
        "エンディングに到達すると、クリアしたことがサーバーに伝わります。",
        "到达结局后，服务器会知道你已完成。"),
    "apn_point_deathlink": trois(
        "DeathLink",
        "DeathLink",
        "DeathLink"),
    "apn_point_deathlink_court": trois(
        "If it is on, one player's death kills everyone.",
        "オンの場合、誰か一人が死ぬと全員が死にます。",
        "开启后，一名玩家死亡会导致全员死亡。"),
    "apn_seed_installee": trois(
        "Archipelago seed installed ({n} places).",
        "Archipelago のシードをインストールしました（{n} か所）。",
        "已安装 Archipelago 种子（{n} 个地点）。"),
    "apn_journal": trois(
        "What happened in the app and during your games. Useful when reporting a problem.",
        "アプリとゲーム中の出来事です。問題を報告するときに役立ちます。",
        "应用和游戏过程中发生的事情。报告问题时很有用。"),
    "apn_journal_vide": trois(
        "Nothing yet.",
        "まだ何もありません。",
        "暂无内容。"),
    "apn_journal_fichier": trois(
        "Show the game's log file",
        "ゲームのログファイルを表示",
        "显示游戏日志文件"),
    # page Aider le projet (ViliHun609, 24/12/2026)
    "aide_sous": trois(
        "How to play, report a problem, or help the project",
        "遊び方、問題の報告、プロジェクトへの協力",
        "游玩指南、反馈问题或帮助本项目"),
    "aide_probleme": trois(
        "Something is not working?",
        "うまく動きませんか？",
        "遇到问题了吗？"),
    "aide_probleme_court": trois(
        "Prepare a report: it gathers what is needed to find the cause. You see everything before anything is sent.",
        "レポートを作成すると、原因を調べるのに必要な情報がまとまります。送る前に、内容をすべて確認できます。",
        "生成一份报告：它会汇总查找原因所需的信息。发送之前，你可以看到全部内容。"),
    "aide_accueil": trois(
        "A step on the Home page is not finished. That may be the cause.",
        "「ホーム」ページに完了していない手順があります。それが原因かもしれません。",
        "主页上有一个步骤尚未完成，这可能就是原因。"),
    "aide_preparer": trois(
        "Prepare a report",
        "レポートを作成",
        "生成报告"),
    "aide_refaire": trois(
        "Prepare it again",
        "もう一度作成",
        "重新生成"),
    "aide_relire": trois(
        "Your personal folder, user name, e-mail and server addresses were removed. Have a quick look before you share it.",
        "個人フォルダー、ユーザー名、メールアドレス、サーバーのアドレスは削除されています。共有する前に、ざっと確認してください。",
        "个人文件夹、用户名、电子邮件和服务器地址已被移除。分享之前请快速看一遍。"),
    "aide_github": trois(
        "Copy and open GitHub",
        "コピーして GitHub を開く",
        "复制并打开 GitHub"),
    "aide_copier": trois(
        "Copy only",
        "コピーのみ",
        "仅复制"),
    "aide_fichier": trois(
        "Save as a file",
        "ファイルに保存",
        "保存为文件"),
    "aide_fermer": trois(
        "Close",
        "閉じる",
        "关闭"),
    "aide_compte": trois(
        "GitHub is the website where the project lives. You need a free account there, and what you post is public.",
        "GitHub はこのプロジェクトを公開しているサイトです。無料のアカウントが必要で、投稿は誰でも見られます。",
        "GitHub 是托管本项目的网站。你需要一个免费账号，发布的内容是公开的。"),
    "aide_copie": trois(
        "Report copied.",
        "レポートをコピーしました。",
        "报告已复制。"),
    "aide_copie_github": trois(
        "Report copied. Paste it on the GitHub page with Ctrl+V.",
        "レポートをコピーしました。GitHub のページに Ctrl+V で貼り付けてください。",
        "报告已复制。请在 GitHub 页面上按 Ctrl+V 粘贴。"),
    "aide_enregistre": trois(
        "Report saved.",
        "レポートを保存しました。",
        "报告已保存。"),
    "aide_autres": trois(
        "Other ways to help",
        "ほかの協力方法",
        "其他帮助方式"),
    "aide_traduire": trois(
        "Translations",
        "翻訳",
        "翻译"),
    "aide_traduire_court": trois(
        "Do you speak Japanese or Chinese? Tell us what sounds wrong.",
        "日本語や中国語が分かる方は、不自然な表現を教えてください。",
        "如果你会日语或中文，请告诉我们哪里读起来不自然。"),
    "aide_traduire_bouton": trois(
        "Suggest a correction",
        "修正を提案",
        "提出修改建议"),
    "aide_releve_court": trois(
        "Records which enemies are in each room while you play, to complete the missing lists.",
        "プレイ中に各部屋の敵を記録し、足りないリストを補います。",
        "在你游玩时记录每个房间的敌人，以补全缺失的列表。"),
    "aide_etape5": trois(
        "5.  Prepare a report at the top of this page and send it with the whole game log, your character and difficulty.",
        "5.  このページの上部でレポートを作成し、ゲームのログ全体、キャラクター、難易度と一緒に送ってください。",
        "5.  在本页顶部生成报告，并连同完整的游戏日志、角色和难度一起发送。"),
    "aide_releve_oui": trois(
        "On",
        "オン",
        "开"),
    "aide_releve_non": trois(
        "Off",
        "オフ",
        "关"),
    # page Sauvegardes (Linux Edition, 24/12/2026)
    "sauv_titre": trois(
        'Saves',
        'セーブ',
        '存档'),
    "sauv_sous": trois(
        'Back up your saves, and keep separate sets for normal and random games.',
        'セーブをバックアップし、通常プレイとランダマイザー用のセットを分けて保管します。',
        '备份存档，并为普通游戏和随机游戏分别保留存档组。'),
    "sauv_actuelles": trois(
        'Your saves now',
        '現在のセーブ',
        '当前存档'),
    "sauv_copier": trois(
        'Back up now',
        '今すぐバックアップ',
        '立即备份'),
    "sauv_dossier": trois(
        'Open the backup folder',
        'バックアップフォルダーを開く',
        '打开备份文件夹'),
    "sauv_series": trois(
        'Save sets',
        'セーブセット',
        '存档组'),
    "sauv_series_court": trois(
        'The game has 8 slots. Each set is its own group of 8, and you choose which one the game uses.',
        'ゲームのスロットは8個です。セットごとに8個のスロットがあり、ゲームが使うセットを選べます。',
        '游戏有 8 个存档位。每个存档组各有 8 个，由你选择游戏使用哪一组。'),
    "sauv_nouvelle": trois(
        'New set',
        '新しいセット',
        '新建存档组'),
    "sauv_nom": trois(
        'Name',
        '名前',
        '名称'),
    "sauv_depart": trois(
        'Start with',
        '最初の内容',
        '初始内容'),
    "sauv_depart_copie": trois(
        'A copy of my saves',
        '今のセーブのコピー',
        '当前存档的副本'),
    "sauv_depart_vide": trois(
        'Empty slots',
        '空のスロット',
        '空存档位'),
    "sauv_note_copie": trois(
        "Keeps your cleared games and unlocked extras. Save over the slots you don't need in this set: the originals stay in the other set.",
        'クリア済みデータと解放した特典を引き継ぎます。このセットで不要なスロットは上書きできます。元のセーブは別のセットに残ります。',
        '保留通关存档和已解锁的奖励。可以在此组中覆盖不需要的存档位，原存档仍保留在另一组中。'),
    "sauv_note_vide": trois(
        '8 free slots, probably without your unlocked extras. The first time, Steam Cloud has to be off for this game, or Steam puts your previous saves back. The app explains how when you use the set.',
        '空きスロットが8個あります。解放した特典はおそらく引き継がれません。初回は、このゲームのSteamクラウドをオフにする必要があります。オンのままだと、Steamが以前のセーブを戻します。手順はセットを使うときに表示されます。',
        '有 8 个空存档位，很可能没有已解锁的奖励。首次使用时必须关闭此游戏的 Steam 云，否则 Steam 会恢复之前的存档。使用该组时会显示操作方法。'),
    "sauv_hasard": trois(
        'Random seeds',
        'ランダム用',
        '随机种子'),
    "sauv_hasard_long": trois(
        'I use this set with random seeds',
        'このセットをランダムシードで使う',
        '此存档组用于随机种子'),
    "sauv_creer": trois(
        'Create the set',
        'セットを作成',
        '创建存档组'),
    "sauv_nuage": trois(
        'After a switch, Steam may say that its cloud saves are different. Choose the files on this computer (local files).',
        '切り替え後、Steamがクラウドのセーブと違うと表示することがあります。このコンピューターのファイル（ローカル）を選んでください。',
        '切换后，Steam 可能提示云存档不一致。请选择此电脑上的文件（本地文件）。'),
    "sauv_copies": trois(
        'Your backups',
        '手動バックアップ',
        '我的备份'),
    "sauv_copies_court": trois(
        'Made before every switch, restore and new seed, and after each random game. The {n} newest are kept.',
        '切り替え、復元、新しいシードの前と、ランダマイザーのプレイ後に自動で作成されます。新しい{n}個を保管します。',
        '每次切换、恢复、安装新种子之前，以及每次随机游戏结束后自动创建。保留最新的 {n} 个。'),
    "sauv_normale": trois(
        'My normal game',
        '通常プレイ',
        '我的普通游戏'),
    "sauv_pris": trois(
        '{n} of 8 slots used',
        '8個中{n}個のスロットを使用',
        '已使用 {n}/8 个存档位'),
    "sauv_vide": trois(
        'Empty',
        '空',
        '空'),
    "sauv_inconnu": trois(
        'Slots unknown',
        'スロット数不明',
        '存档位未知'),
    "sauv_derniere": trois(
        'last saved {date}',
        '最終セーブ {date}',
        '上次保存 {date}'),
    "sauv_aucune": trois(
        'No saves yet. The game creates them the first time you save.',
        'セーブはまだありません。ゲームで初めてセーブすると作成されます。',
        '还没有存档。首次在游戏中保存时会创建。'),
    "sauv_introuvable": trois(
        'Saves not available',
        'セーブを利用できません',
        '无法使用存档'),
    "sauv_introuvable_aide": trois(
        "The game's save folder was not found in Steam. Start the game once, then come back.",
        'Steam内にゲームのセーブフォルダーが見つかりません。一度ゲームを起動してから戻ってください。',
        '在 Steam 中找不到游戏的存档文件夹。请先启动一次游戏，然后再回来。'),
    "sauv_en_service": trois(
        'In use',
        '使用中',
        '使用中'),
    "sauv_utiliser": trois(
        'Use this set',
        'このセットを使う',
        '使用此组'),
    "sauv_renommer": trois(
        'Rename',
        '名前を変更',
        '重命名'),
    "sauv_supprimer": trois(
        'Delete the set',
        'セットを削除',
        '删除存档组'),
    "sauv_supprimer_copie": trois(
        'Delete the backup',
        'バックアップを削除',
        '删除备份'),
    "sauv_pas_de_copie": trois(
        'No backups yet.',
        'バックアップはまだありません。',
        '还没有备份。'),
    "sauv_restaurer": trois(
        'Restore',
        '復元',
        '恢复'),
    "sauv_toutes": trois(
        'Show all {n}',
        '{n}個すべて表示',
        '显示全部 {n} 个'),
    "sauv_moins": trois(
        'Show fewer',
        '表示を減らす',
        '收起'),
    "sauv_raison_seed": trois(
        'before a new seed',
        '新しいシードの前',
        '安装新种子前'),
    "sauv_raison_changement": trois(
        'before switching',
        '切り替え前',
        '切换前'),
    "sauv_raison_restauration": trois(
        'before restoring',
        '復元前',
        '恢复前'),
    "sauv_raison_suppression": trois(
        'deleted set',
        '削除したセット',
        '已删除的组'),
    "sauv_avis_jeu": trois(
        'The game is running. Close it to back up, switch or restore.',
        'ゲームが起動中です。バックアップ、切り替え、復元をするには終了してください。',
        '游戏正在运行。请先关闭游戏，再进行备份、切换或恢复。'),
    "sauv_avis_nuage": trois(
        'Steam Cloud put your previous saves back into “{serie}”. Nothing is lost. To get the empty slots, turn off Steam Cloud for this game (Steam > right-click the game > Properties > General), then click the button.',
        'Steamクラウドが以前のセーブを「{serie}」に戻しました。失われたものはありません。空のスロットを使うには、このゲームのSteamクラウドをオフにして（Steam > ゲームを右クリック > プロパティ > 一般）、ボタンを押してください。',
        'Steam 云已将之前的存档恢复到“{serie}”。没有丢失任何内容。要使用空存档位，请关闭此游戏的 Steam 云（Steam > 右键点击游戏 > 属性 > 通用），然后点击按钮。'),
    "sauv_avis_normale": trois(
        "You're using “{serie}”, but a random seed is installed. Its items would be mixed into this game. Switch sets, or remove the seed on the Home page.",
        '「{serie}」を使用中ですが、ランダムシードがインストールされています。このゲームにランダムなアイテムが混ざります。セットを切り替えるか、ホームでシードを削除してください。',
        '你正在使用“{serie}”，但已安装随机种子，随机物品会混入此游戏。请切换存档组，或在主页移除种子。'),
    "sauv_avis_hasard": trois(
        "You're using “{serie}”, but no random seed is active. These games need their seed to continue properly.",
        '「{serie}」を使用中ですが、有効なランダムシードがありません。正しく続けるには、そのゲームのシードが必要です。',
        '你正在使用“{serie}”，但没有启用随机种子。这些游戏需要对应的种子才能正常继续。'),
    "sauv_lancer_titre": trois(
        "Set and seed don't match",
        'セットとシードが一致しません',
        '存档组与种子不匹配'),
    "sauv_lancer": trois(
        'Launch anyway',
        'このまま起動',
        '仍然启动'),
    "sauv_voir": trois(
        'Open Saves',
        'セーブを開く',
        '打开存档页'),
    "sauv_utiliser_titre": trois(
        'Use “{serie}”?',
        '「{serie}」を使いますか？',
        '使用“{serie}”？'),
    "sauv_utiliser_texte": trois(
        'The saves of “{active}” are put away safely, with a backup. You can switch back at any time.',
        '「{active}」のセーブはバックアップとともに安全に保管されます。いつでも元に戻せます。',
        '“{active}”的存档会连同备份一起妥善保存。你可以随时切换回来。'),
    "sauv_restaurer_titre": trois(
        'Restore “{nom}”?',
        '「{nom}」を復元しますか？',
        '恢复“{nom}”？'),
    "sauv_restaurer_texte": trois(
        'It comes from “{serie}” and replaces the current saves of “{active}”. These are backed up first.',
        '「{serie}」のバックアップで、「{active}」の現在のセーブを置き換えます。現在のセーブは先にバックアップされます。',
        '此备份来自“{serie}”，将替换“{active}”的当前存档。当前存档会先备份。'),
    "sauv_supprimer_titre": trois(
        'Delete “{serie}”?',
        '「{serie}」を削除しますか？',
        '删除“{serie}”？'),
    "sauv_supprimer_texte": trois(
        'Its saves stay in the automatic backups for a while, but the oldest ones are removed over time.',
        'セーブは自動バックアップにしばらく残りますが、古いものから順に削除されます。',
        '其存档会在自动备份中保留一段时间，但最旧的备份会逐渐被删除。'),
    "sauv_supprimer_copie_texte": trois(
        'The backup “{nom}” will be gone for good.',
        'バックアップ「{nom}」は完全に削除されます。',
        '备份“{nom}”将被永久删除。'),
    "sauv_nom_pris": trois(
        'Another set already has this name.',
        'この名前のセットは既にあります。',
        '已有同名的存档组。'),
    "sauv_nom_vide": trois(
        'Give the set a name.',
        'セットに名前を付けてください。',
        '请为存档组命名。'),
    "sauv_fait_copie": trois(
        'Saves backed up',
        'セーブをバックアップしました',
        '存档已备份'),
    "sauv_fait_creer": trois(
        '“{serie}” created',
        '「{serie}」を作成しました',
        '已创建“{serie}”'),
    "sauv_fait_utiliser": trois(
        'The game now uses “{serie}”',
        'ゲームは「{serie}」を使います',
        '游戏现在使用“{serie}”'),
    "sauv_fait_restaurer": trois(
        'Backup restored',
        'バックアップを復元しました',
        '备份已恢复'),
    "sauv_fait_supprimer": trois(
        '“{serie}” deleted',
        '「{serie}」を削除しました',
        '已删除“{serie}”'),
    "sauv_fait_supprimer_copie": trois(
        'Backup deleted',
        'バックアップを削除しました',
        '备份已删除'),
    "sauv_echec_seed": trois(
        'Your saves could not be backed up before this seed. The seed does not change them, but have a look at the Saves page.',
        'このシードの前にセーブをバックアップできませんでした。シードはセーブを変更しませんが、セーブページを確認してください。',
        '安装此种子前未能备份存档。种子不会更改存档，但请查看存档页。'),
    "sauv_err_jeu": trois(
        'Close the game first.',
        '先にゲームを終了してください。',
        '请先关闭游戏。'),
    "sauv_err_copie": trois(
        'The copy failed (disk full or protected?). Your current saves were not changed.',
        'コピーに失敗しました（空き容量不足または書き込み禁止？）。現在のセーブは変更されていません。',
        '复制失败（磁盘已满或受保护？）。当前存档未更改。'),
    "sauv_err_lecture": trois(
        "The game's save file cannot be read.",
        'ゲームのセーブファイルを読み込めません。',
        '无法读取游戏的存档文件。'),
    "sauv_err_abimee": trois(
        'This file is damaged or missing, so it was not used. Your current saves were not changed.',
        'このファイルは破損しているか見つからないため、使用しませんでした。現在のセーブは変更されていません。',
        '此文件已损坏或丢失，因此未使用。当前存档未更改。'),
    "sauv_err_index": trois(
        'The list of sets and backups cannot be read. Nothing was changed. The files are still in the backup folder.',
        'セットとバックアップの一覧を読み込めません。何も変更していません。ファイルはバックアップフォルダーに残っています。',
        '无法读取存档组和备份列表。未做任何更改，文件仍在备份文件夹中。'),
    "sauv_err_absente": trois(
        'This set or backup no longer exists.',
        'このセットまたはバックアップはもうありません。',
        '此存档组或备份已不存在。'),
    "sauv_err_active": trois(
        'The set in use cannot be deleted.',
        '使用中のセットは削除できません。',
        '无法删除正在使用的存档组。'),
    "sauv_note_vierge": trois(
        '8 free slots, probably without your unlocked extras. The app kept an empty save file made by your game, so Steam Cloud can stay on.',
        '空きスロットが8個あります。解放した特典はおそらく引き継がれません。ゲームが作成した空のセーブファイルを保管しているため、Steamクラウドはオンのままで構いません。',
        '有 8 个空存档位，很可能没有已解锁的奖励。应用已保留游戏创建的空存档文件，因此可以保持 Steam 云开启。'),
    "sauv_avis_vide": trois(
        '“{serie}” is empty. Before you launch the game, turn off Steam Cloud for it (Steam > right-click the game > Properties > General), or Steam puts your previous saves back. Start the game, save once and close it. You can then turn Steam Cloud on again.',
        '「{serie}」は空です。ゲームを起動する前に、このゲームのSteamクラウドをオフにしてください（Steam > ゲームを右クリック > プロパティ > 一般）。オンのままだと、Steamが以前のセーブを戻します。ゲームを起動し、一度セーブして終了したら、Steamクラウドをオンに戻せます。',
        '“{serie}”是空的。启动游戏前，请关闭此游戏的 Steam 云（Steam > 右键点击游戏 > 属性 > 通用），否则 Steam 会恢复之前的存档。启动游戏，保存一次后关闭，然后即可重新开启 Steam 云。'),
    "sauv_revider": trois(
        'Empty this set again',
        'このセットをもう一度空にする',
        '重新清空此组'),
    "sauv_fait_revider": trois(
        'Emptied again. The previous saves were backed up',
        'もう一度空にしました。以前のセーブはバックアップ済みです',
        '已重新清空，之前的存档已备份'),
    "sauv_nuage_titre": trois(
        'Fix a Steam Cloud problem',
        'Steamクラウドの問題を解決',
        '解决 Steam 云问题'),
    "sauv_nuage_vide": trois(
        'If your old saves come back in an empty set',
        '空のセットに以前のセーブが戻ってしまう場合',
        '如果旧存档又出现在空存档组中'),
    "sauv_nuage_1": trois(
        'In Steam, right-click the game > Properties > General, and turn off Steam Cloud.',
        'Steamでゲームを右クリック > プロパティ > 一般を開き、Steamクラウドをオフにします。',
        '在 Steam 中右键点击游戏 > 属性 > 通用，关闭 Steam 云。'),
    "sauv_nuage_2": trois(
        'On this page, use the empty set. If your old saves are already in it, click “Empty this set again” at the top.',
        'このページで空のセットを使用します。すでに以前のセーブが入っている場合は、上部の「このセットをもう一度空にする」を押します。',
        '在本页使用空存档组。如果其中已有旧存档，请点击顶部的“重新清空此组”。'),
    "sauv_nuage_3": trois(
        'Launch the game, save once and close it.',
        'ゲームを起動し、一度セーブして終了します。',
        '启动游戏，保存一次，然后关闭。'),
    "sauv_nuage_4": trois(
        'Come back here: the set should show 1 of 8 slots used.',
        'このページに戻ります。セットのスロット使用数が8個中1個になっていれば成功です。',
        '回到本页：该组应显示 8 个存档位中已使用 1 个。'),
    "sauv_nuage_5": trois(
        'Switch to the set whose saves you want in the cloud, then turn Steam Cloud on again. If Steam asks, choose the files on this computer.',
        'クラウドに保存したいセットに切り替えてから、Steamクラウドをオンに戻します。Steamに聞かれたら、このコンピューターのファイルを選んでください。',
        '切换到你想保存在云端的存档组，然后重新开启 Steam 云。如果 Steam 询问，请选择此电脑上的文件。'),
    "sauv_rappel": trois(
        "The app couldn't back up your random game's saves by itself. Check your free disk space, then try again here.",
        'ランダマイザーのセーブを自動でバックアップできませんでした。ディスクの空き容量を確認し、ここでもう一度お試しください。',
        '应用无法自动备份随机游戏的存档。请检查磁盘可用空间，然后在此重试。'),
    "qdv_inconnue": trois(
        'unknown',
        '不明',
        '未知'),
    "qdv_ecran_principal": trois(
        "The game thinks {petit} ({taille}) is your main screen, so it forgets {voulue} and can open in a small window next time. Make {grand} the main screen, then save a resolution.",
        'ゲームは{petit}（{taille}）をメイン画面と認識しているため、{voulue}の設定が失われ、次回は小さいウィンドウで開くことがあります。{grand}をメイン画面にしてから、解像度を保存してください。',
        '游戏把 {petit}（{taille}）当作主屏幕，因此会丢失 {voulue} 的设置，下次可能以小窗口打开。请将 {grand} 设为主屏幕，然后保存分辨率。'),
    "qdv_ecran_changer": trois(
        'Make {grand} the main screen',
        '{grand}をメイン画面にする',
        '将 {grand} 设为主屏幕'),
    "qdv_ecran_fait": trois(
        '{grand} is the main screen until you log out',
        'ログアウトするまで{grand}がメイン画面になります',
        '在注销之前，{grand} 将作为主屏幕'),
    "qdv_ecran_echec": trois(
        "The main screen could not be changed. Try your desktop's display settings.",
        'メイン画面を変更できませんでした。デスクトップのディスプレイ設定をお試しください。',
        '无法更改主屏幕。请尝试在桌面的显示设置中更改。'),
    "qdv_resolution_perdue": trois(
        'The game lost its resolution and can open in a small window. Check the one below, then click Save.',
        'ゲームの解像度設定が失われたため、小さいウィンドウで開くことがあります。下の解像度を確認して保存してください。',
        '游戏丢失了分辨率设置，可能以小窗口打开。请检查下方的分辨率，然后保存。'),
    "qdv_lancer_titre": trois(
        'The game may open in the wrong size',
        'ゲームが正しくないサイズで開く可能性があります',
        '游戏可能以错误的尺寸打开'),
    "qdv_lancer_texte": trois(
        "Its saved resolution can't be used on your main screen. Quality of Life shows how to fix it.",
        '保存されている解像度は、メイン画面では使えません。直し方は「快適性」ページに表示されます。',
        '保存的分辨率无法在主屏幕上使用。请在“便利设置”页面查看解决方法。'),
    "qdv_voir": trois(
        'Fix it',
        '修正する',
        '去修复'),
    "sauv_prudence": trois(
        'Always back up your saves before you play with random seeds or mods. Saves can break or get lost.',
        'ランダムシードやMODで遊ぶ前に、必ずセーブをバックアップしてください。セーブは壊れたり失われたりすることがあります。',
        '使用随机种子或模组游玩之前，请务必备份存档。存档可能会损坏或丢失。'),
    "sauv_copies_auto": trois(
        'Automatic backups',
        '自動バックアップ',
        '自动备份'),
    "sauv_copies_main": trois(
        'Made with “Back up now”. They stay until you delete them.',
        '「今すぐバックアップ」で作成したものです。削除するまで残ります。',
        '通过“立即备份”创建。会一直保留，直到你删除。'),
    "sauv_raison_jeu": trois(
        'after a random game',
        'ランダマイザーのプレイ後',
        '随机游戏之后'),
    "sauv_fait_auto": trois(
        "Your random game's saves were backed up",
        'ランダマイザーのセーブをバックアップしました',
        '已备份随机游戏的存档'),
    "sauv_nom_copie": trois(
        'Name this backup',
        'バックアップの名前',
        '为备份命名'),
    "sauv_nom_copie_texte": trois(
        'For example “Before modding”. Leave it empty to use the date.',
        '例：「MOD導入前」。空欄の場合は日付が使われます。',
        '例如“安装模组前”。留空则使用日期。'),
    "court_sans_soins": trois(
        "No herbs, sprays or first aid boxes to pick up.",
        "ハーブ、スプレー、救急箱が落ちていません。",
        "捡不到草药、喷雾和急救箱。"),
    "court_sans_munitions": trois(
        "No ammo to pick up. Weapons you find are still loaded.",
        "弾薬が落ちていません。見つけた武器には弾が入っています。",
        "捡不到弹药。找到的武器里仍有子弹。"),
    "court_sans_rubans": trois(
        "No ink ribbons to pick up: you can hardly save.",
        "インクリボンが落ちていません。セーブがほとんどできません。",
        "捡不到色带：几乎无法存档。"),
    "court_sans_defense": trois(
        "No daggers, flash grenades or battery packs to break free with.",
        "ダガー、閃光手榴弾、バッテリーパックが落ちていません。",
        "捡不到匕首、闪光手榴弹和电池，无法用来挣脱。"),
    "court_autodefense_partout": trois(
        "The items you choose become guns with a single bullet.",
        "選んだアイテムが、弾が1発だけの護身用の銃になります。",
        "你选择的物品会变成只有一发子弹的防身手枪。"),
    "court_portes_malle": trois(
        "Open the item box from any room, until you find a real one.",
        "本物を見つけるまで、どの部屋でもアイテムボックスを開けます。",
        "找到真正的道具箱之前，可在任何房间打开道具箱。"),
    "court_portes_digicode": trois(
        "The keypad door in the residence is open: no code to find.",
        "寄宿舎のキーパッドの扉が開いています。コードは不要です。",
        "宿舍的密码门已打开，不用找密码。"),
    "court_portes_rebecca": trois(
        "Take all the time you need to reach Rebecca.",
        "レベッカのもとへ行くのに時間制限がありません。",
        "前往救瑞贝卡没有时间限制。"),
    "seed_vue_chemin": trois(
        "Find a path",
        "道を探す",
        "查找路线"),
    "seed_note_chemin": trois(
        "Left: the door to take, named after the room it led to in the original game. Middle: where it leads now. Right: what you need.",
        "左：通る扉（元のゲームでの行き先の名前）。中央：今の行き先。右：必要なもの。",
        "左：要走的门（以原版中通往的房间命名）。中：现在通往哪里。右：需要什么。"),
    "seed_sans_details": trois(
        "Seed {graine} is installed in the game, but its details are not on this computer. It still works in the game. To see it here, create it again with the same number and options.",
        "シード {graine} はゲームに入っていますが、詳細がこのパソコンにありません。ゲームでは問題なく動きます。ここで見るには、同じ番号と設定でもう一度作成してください。",
        "种子 {graine} 已安装到游戏中，但这台电脑上没有它的详细信息。游戏中仍可正常使用。要在这里查看，请用相同的编号和选项重新生成。"),
    "gard_page": trois(
        'My runs',
        'マイプレイ',
        '我的游玩'),
    "gard_sous": trois(
        'Keep seeds under a name and switch between them.',
        'シードに名前を付けて保存し、切り替えられます。',
        '为种子命名保存，并随时切换。'),
    "gard_installee": trois(
        'Installed seed',
        'インストール中のシード',
        '已安装的种子'),
    "gard_titre": trois(
        'Saved seeds',
        '保存したシード',
        '已保存的种子'),
    "gard_court": trois(
        'A save only fits the seed it was started with. When you switch seeds, use the matching save set too.',
        'セーブは、開始したときのシードでのみ正しく遊べます。シードを切り替えたら、対応するセーブセットも使ってください。',
        '存档只适用于开始游戏时的种子。切换种子时，也请使用对应的存档组。'),
    "gard_garder": trois(
        'Save this seed',
        'このシードを保存',
        '保存此种子'),
    "gard_nom_texte": trois(
        'Choose a name you will recognize, such as “Jill, random doors”.',
        '「ジル、ドアランダム」など、分かりやすい名前を付けてください。',
        '取一个容易辨认的名字，例如“吉尔，随机门”。'),
    "gard_nom_pris": trois(
        'Another saved seed already has this name.',
        'この名前のシードは既にあります。',
        '已有同名的种子。'),
    "gard_aucune": trois(
        'No seed installed',
        'シードなし',
        '未安装种子'),
    "gard_pas_de_jeu": trois(
        'Game not found',
        'ゲームが見つかりません',
        '未找到游戏'),
    "gard_aucune_aide": trois(
        'Generate a seed, or use one of your saved seeds below.',
        'シードを生成するか、下の保存したシードを使ってください。',
        '请生成一个种子，或使用下方已保存的种子。'),
    "gard_pas_gardee": trois(
        'Not saved yet.',
        'まだ保存されていません。',
        '尚未保存。'),
    "gard_archipelago": trois(
        'This seed belongs to an Archipelago game. It comes back when you connect, so it is not saved here.',
        'これはArchipelagoのゲームのシードです。接続すると戻るため、ここには保存しません。',
        '此种子属于 Archipelago 游戏。连接后会自动恢复，因此不在此保存。'),
    "gard_vide": trois(
        'No saved seeds yet.',
        '保存したシードはまだありません。',
        '还没有已保存的种子。'),
    "gard_en_service": trois(
        'Installed',
        'インストール中',
        '已安装'),
    "gard_date": trois(
        'saved {date}',
        '{date} に保存',
        '保存于 {date}'),
    "gard_utiliser": trois(
        'Use this seed',
        'このシードを使う',
        '使用此种子'),
    "gard_supprimer": trois(
        'Delete the saved seed',
        '保存したシードを削除',
        '删除已保存的种子'),
    "gard_utiliser_texte": trois(
        'It replaces the seed installed in the game. Your saves are not changed.',
        'ゲームにインストール中のシードを置き換えます。セーブは変更されません。',
        '它将替换游戏中已安装的种子。你的存档不会改变。'),
    "gard_utiliser_garde": trois(
        'The seed installed now is not saved yet, so the app keeps it as “{nom}”.',
        '現在のシードはまだ保存されていないため、「{nom}」として保存します。',
        '当前安装的种子尚未保存，应用会将其保存为“{nom}”。'),
    "gard_utiliser_archipelago": trois(
        'The seed installed now belongs to an Archipelago game. Connect again on the Archipelago page to get it back.',
        '現在のシードはArchipelagoのゲームのものです。戻すには、Archipelagoページでもう一度接続してください。',
        '当前安装的种子属于 Archipelago 游戏。要恢复它，请在 Archipelago 页面重新连接。'),
    "gard_supprimer_texte": trois(
        'This saved seed will be gone for good.',
        'この保存したシードは完全に削除されます。',
        '此已保存的种子将被永久删除。'),
    "gard_supprimer_active": trois(
        'The saved copy will be gone for good. The seed stays installed in the game until you use another one.',
        '保存したコピーは完全に削除されます。別のシードを使うまで、ゲームにはインストールされたままです。',
        '已保存的副本将被永久删除。在使用其他种子之前，它仍会保留在游戏中。'),
    "gard_avis_jeu": trois(
        'The game is running, so you cannot switch seeds. Close the game first.',
        'ゲームの実行中はシードを切り替えられません。先にゲームを終了してください。',
        '游戏正在运行，无法切换种子。请先关闭游戏。'),
    "gard_avis_serie": trois(
        'This seed was last used with the save set “{avant}”, but “{active}” is in use now.',
        'このシードは前回セーブセット「{avant}」で使われましたが、現在は「{active}」が使用中です。',
        '此种子上次使用的是存档组“{avant}”，但当前使用的是“{active}”。'),
    "gard_voir_sauv": trois(
        'Open Saves',
        'セーブを開く',
        '打开存档页'),
    "gard_bonne_serie": trois(
        'The current set is right',
        '現在のセットで正しい',
        '当前存档组是对的'),
    "gard_fait_garder": trois(
        '“{nom}” is saved.',
        '「{nom}」を保存しました。',
        '“{nom}”已保存。'),
    "gard_fait_utiliser": trois(
        '“{nom}” is installed.',
        '「{nom}」をインストールしました。',
        '“{nom}”已安装。'),
    "gard_fait_supprimer": trois(
        '“{nom}” is deleted.',
        '「{nom}」を削除しました。',
        '“{nom}”已删除。'),
    "gard_err_copie": trois(
        'The file could not be written or removed (disk full or protected?). The seed in the game was not changed.',
        'ファイルの書き込みまたは削除に失敗しました（空き容量不足または書き込み禁止？）。ゲームのシードは変更されていません。',
        '文件无法写入或删除（磁盘已满或受保护？）。游戏中的种子未更改。'),
    "gard_err_absente": trois(
        'There is no seed in the game to save.',
        '保存できるシードがゲームにありません。',
        '游戏中没有可保存的种子。'),
    "gard_err_disparue": trois(
        'This saved seed no longer exists.',
        'この保存したシードはもうありません。',
        '此已保存的种子已不存在。'),
    "gard_err_archipelago": trois(
        'An Archipelago seed cannot be saved here.',
        'Archipelagoのシードはここに保存できません。',
        'Archipelago 种子无法在此保存。'),
    "gard_err_abimee": trois(
        'This saved seed is damaged, so it was not used. The seed in the game was not changed.',
        'この保存したシードは破損しているため、使用しませんでした。ゲームのシードは変更されていません。',
        '此已保存的种子已损坏，因此未使用。游戏中的种子未更改。'),
    "gard_err_jeu_introuvable": trois(
        'The game folder was not found.',
        'ゲームフォルダーが見つかりません。',
        '未找到游戏文件夹。'),
    "gard_err_ennemis": trois(
        'This seed has random enemies, and their files are missing from the game. Extract them first: Generate a seed, Enemies.',
        'このシードは敵ランダムですが、必要なファイルがゲームにありません。先に「シードを生成」の敵の項目で抽出してください。',
        '此种子包含随机敌人，但游戏中缺少所需文件。请先在“生成种子”的敌人部分提取。'),
    "guide_titre": trois(
        'How to play',
        '遊び方',
        '游玩指南'),
    "guide_pret": trois(
        'Ready to play',
        '準備完了',
        '准备就绪'),
    "guide_menu": trois(
        'Open the menu in the game, to choose what it shows you: items left on the map, keys found, room plan. The game does not pause.',
        'ゲーム内メニューを開き、表示する内容（マップの残りアイテム、入手した鍵、部屋の見取り図）を選べます。ゲームは止まりません。',
        '打开游戏内菜单，选择显示的内容：地图上剩余的物品、已找到的钥匙、房间平面图。游戏不会暂停。'),
    "guide_manette": trois(
        'Controller: {boutons}.',
        'コントローラー：{boutons}',
        '手柄：{boutons}。'),
    "guide_cacher": trois(
        'Hide or show the tracker.',
        'トラッカーの表示・非表示を切り替えます。',
        '隐藏或显示追踪器。'),
    "guide_coupe": trois(
        'The menu inside the game is turned off. You can turn it on in “{page}”.',
        'ゲーム内メニューはオフです。「{page}」でオンにできます。',
        '游戏内菜单已关闭。可在“{page}”中打开。'),
    "guide_retrouver": trois(
        'You can read this again at any time in “{page}”.',
        'この内容は「{page}」でいつでも確認できます。',
        '随时可以在“{page}”中再次查看。'),
    "guide_compris": trois(
        'Got it',
        '了解',
        '知道了'),
    "guide_accueil": trois(
        'Install or remove the randomizer.',
        'ランダマイザーの導入や削除をします。',
        '安装或移除随机器。'),
    "guide_generer": trois(
        'Choose your options and create a new seed: where every item is for one playthrough.',
        'オプションを選び、新しいシード（1回のプレイでのアイテム配置）を作ります。',
        '选择选项并创建新种子，即一次游玩中所有物品的位置。'),
    "guide_seed": trois(
        'Lost or stuck? Find an item or check a room, without seeing everything.',
        '迷ったときは、全部を見ずにアイテムを探したり、部屋を調べたりできます。',
        '迷路或卡住了？可以查找物品或检查房间，而不会看到全部内容。'),
    "guide_parties": trois(
        'Keep a seed under a name, and come back to it later.',
        'シードに名前を付けて保存し、後で戻れます。',
        '为种子命名保存，以后再继续。'),
    "guide_sauv": trois(
        'Back up your saves before a new run, and keep random and normal games apart.',
        '新しく始める前にセーブをバックアップし、ランダムと通常のプレイを分けて保管します。',
        '开始新的游玩前请备份存档，并将随机游戏与普通游戏分开保存。'),
    "guide_qualite": trois(
        'Change the display settings, and skip doors, logos and the introduction.',
        '表示設定の変更、ドア演出・ロゴ・イントロのスキップができます。',
        '更改显示设置，跳过开门动画、标志和开场。'),
    "guide_archipelago": trois(
        'Play together with other people, each in their own game.',
        'ほかの人と、それぞれのゲームで一緒に遊べます。',
        '与其他人联机，各自游玩自己的游戏。'),
    "onglet_aide": trois("Help", "ヘルプ", "帮助"),
    "generer_bloque_releve": trois(
        "Survey mode is on: turn it off on the Help page to generate a seed.",
        "調査モードが有効です。シードを生成するには、ヘルプページでオフにしてください。",
        "调查模式已开启。要生成种子，请先在帮助页中关闭它。"),
    "credits_original": trois(
        'Original project',
        '元のプロジェクト',
        '原项目'),
    "credits_equipe": trois(
        'Who makes it',
        '制作',
        '制作人员'),
    "info_rehdsm": trois(
        "RE HD Save Manager (wwlckr): the layout of the game's save file, used by the Saves page.",
        'RE HD Save Manager（wwlckr）：セーブページで使っている、ゲームのセーブファイルの構造。',
        'RE HD Save Manager（wwlckr）：存档页所用的游戏存档文件结构。'),
    "info_icones": trois(
        "Lucide and JetBrains Mono: the app's icons, and the font of its titles and numbers.",
        'Lucide と JetBrains Mono：アプリのアイコンと、見出しと数字のフォント。',
        'Lucide 和 JetBrains Mono：应用的图标，以及标题和数字的字体。'),
    # page Archipelago refaite et fenêtre du .yaml (Jojo, 31/12/2026)
    "ap2_v_etapes": (
        "Étapes",
        "Steps",
        "手順",
        "Pasos",
        "Passos",
        "Шаги",
        "步骤",
        "Schritte",
        "Passaggi",
    ),
    "ap2_v_fichier": ("Fichier", "File", "ファイル", "Archivo", "Ficheiro", "Файл", "文件", "Datei", "File"),
    "ap2_v_touches": (
        "Touches en jeu",
        "In-game keys",
        "ゲーム内の操作",
        "Teclas en el juego",
        "Teclas no jogo",
        "Клавиши в игре",
        "游戏内按键",
        "Tasten im Spiel",
        "Tasti in gioco",
    ),
    "ap2_v_aide": (
        "Aide",
        "Help",
        "ヘルプ",
        "Ayuda",
        "Ajuda",
        "Справка",
        "帮助",
        "Hilfe",
        "Aiuto",
    ),
    "ap2_e1": (
        "Crée ton fichier de joueur",
        "Create your player file",
        "プレイヤーファイルを作る",
        "Crea tu archivo de jugador",
        "Cria o teu ficheiro de jogador",
        "Создайте свой файл игрока",
        "创建你的玩家文件",
        "Erstelle deine Spielerdatei",
        "Crea il tuo file giocatore",
    ),
    "ap2_e1_note": (
        "Choisis ton personnage et tes options. Tout se règle dans une fenêtre à part, sans toucher au mode solo.",
        "Pick your character and options. Everything is set in its own window, without touching solo mode.",
        "キャラクターとオプションを選びます。専用ウィンドウで設定し、ソロモードには影響しません。",
        "Elige tu personaje y tus opciones. Todo se ajusta en una ventana aparte, sin tocar el modo solo.",
        "Escolhe a tua personagem e as tuas opções. Tudo se define numa janela à parte, sem mexer no modo solo.",
        "Выберите персонажа и опции. Всё настраивается в отдельном окне и не меняет одиночный режим.",
        "选择角色和选项。一切都在单独的窗口中设置，不影响单人模式。",
        "Wähle Figur und Optionen. Alles wird in einem eigenen Fenster eingestellt, der Solomodus bleibt unberührt.",
        "Scegli personaggio e opzioni. Tutto si imposta in una finestra a parte, senza toccare la modalità solo.",
    ),
    "ap2_e1_fait": (
        "Fichier prêt : {fichier}",
        "File ready: {fichier}",
        "ファイル準備完了：{fichier}",
        "Archivo listo: {fichier}",
        "Ficheiro pronto: {fichier}",
        "Файл готов: {fichier}",
        "文件已就绪：{fichier}",
        "Datei bereit: {fichier}",
        "File pronto: {fichier}",
    ),
    "ap2_modifier": (
        "Modifier mon fichier .yaml",
        "Change my .yaml file",
        "自分の .yaml を変更",
        "Cambiar mi archivo .yaml",
        "Mudar o meu ficheiro .yaml",
        "Изменить мой файл .yaml",
        "修改我的 .yaml 文件",
        "Meine .yaml-Datei ändern",
        "Modifica il mio file .yaml",
    ),
    "ap2_e2": (
        "Envoie-le à l'hôte de la partie",
        "Send it to the host",
        "ホストに送る",
        "Envíalo al anfitrión",
        "Envia-o ao anfitrião",
        "Отправьте его организатору",
        "把它发给主持人",
        "Schicke sie dem Host",
        "Invialo all'host",
    ),
    "ap2_e2_note": (
        "L'hôte est la personne qui rassemble les fichiers de tout le monde et crée la partie.",
        "The host is the person who gathers everyone's files and creates the game.",
        "ホストとは、全員のファイルを集めてパーティを作る人です。",
        "El anfitrión es quien reúne los archivos de todos y crea la partida.",
        "O anfitrião é quem reúne os ficheiros de todos e cria a partida.",
        "Организатор собирает файлы всех игроков и создаёт партию.",
        "主持人负责收集所有人的文件并创建游戏。",
        "Der Host sammelt die Dateien aller Spieler und erstellt die Partie.",
        "L'host è chi raccoglie i file di tutti e crea la partita.",
    ),
    "ap2_montrer": (
        "Montrer mon fichier",
        "Show my file",
        "ファイルを表示",
        "Mostrar mi archivo",
        "Mostrar o meu ficheiro",
        "Показать мой файл",
        "显示我的文件",
        "Meine Datei zeigen",
        "Mostra il mio file",
    ),
    "ap2_hote": (
        "C'est moi l'hôte",
        "I am the host",
        "自分がホストです",
        "Yo soy el anfitrión",
        "Eu sou o anfitrião",
        "Организатор — я",
        "我是主持人",
        "Ich bin der Host",
        "Sono io l'host",
    ),
    "ap2_hote_note": (
        "1. Installe le monde Resident Evil dans Archipelago avec le bouton ci-dessous.\n2. Mets les fichiers .yaml de tous les joueurs dans le dossier « Players » d'Archipelago.\n3. Dans le lanceur Archipelago, clique sur « Generate » : la partie arrive dans le dossier « output ».\n4. Envoie ce fichier sur archipelago.gg (« Host Game »), puis donne l'adresse et le port aux autres.",
        "1. Install the Resident Evil world into Archipelago with the button below.\n2. Put every player's .yaml file in Archipelago's \"Players\" folder.\n3. In the Archipelago launcher, click \"Generate\": the game appears in the \"output\" folder.\n4. Upload that file to archipelago.gg (\"Host Game\"), then give the address and port to the others.",
        "1. 下のボタンで Resident Evil のワールドを Archipelago に導入します。\n2. 全員の .yaml を Archipelago の「Players」フォルダーに入れます。\n3. Archipelago ランチャーで「Generate」をクリックすると、「output」フォルダーに出力されます。\n4. そのファイルを archipelago.gg（「Host Game」）にアップロードし、アドレスとポートを全員に伝えます。",
        "1. Instala el mundo de Resident Evil en Archipelago con el botón de abajo.\n2. Pon los archivos .yaml de todos en la carpeta «Players» de Archipelago.\n3. En el lanzador de Archipelago, pulsa «Generate»: la partida aparece en la carpeta «output».\n4. Sube ese archivo a archipelago.gg («Host Game») y da la dirección y el puerto a los demás.",
        "1. Instala o mundo de Resident Evil no Archipelago com o botão abaixo.\n2. Põe os ficheiros .yaml de todos na pasta «Players» do Archipelago.\n3. No lançador do Archipelago, clica em «Generate»: a partida aparece na pasta «output».\n4. Envia esse ficheiro para archipelago.gg («Host Game») e dá o endereço e a porta aos outros.",
        "1. Установите мир Resident Evil в Archipelago кнопкой ниже.\n2. Положите файлы .yaml всех игроков в папку «Players» Archipelago.\n3. В лаунчере Archipelago нажмите «Generate»: партия появится в папке «output».\n4. Загрузите этот файл на archipelago.gg («Host Game») и сообщите остальным адрес и порт.",
        "1. 用下面的按钮把 Resident Evil 世界安装到 Archipelago。\n2. 把所有玩家的 .yaml 放进 Archipelago 的“Players”文件夹。\n3. 在 Archipelago 启动器中点击“Generate”：结果会出现在“output”文件夹。\n4. 把该文件上传到 archipelago.gg（“Host Game”），再把地址和端口告诉其他人。",
        "1. Installiere die Resident-Evil-Welt mit der Schaltfläche unten in Archipelago.\n2. Lege die .yaml-Dateien aller Spieler in den Ordner „Players“ von Archipelago.\n3. Klicke im Archipelago-Launcher auf „Generate“: Die Partie landet im Ordner „output“.\n4. Lade diese Datei auf archipelago.gg hoch („Host Game“) und gib Adresse und Port weiter.",
        "1. Installa il mondo di Resident Evil in Archipelago con il pulsante qui sotto.\n2. Metti i file .yaml di tutti nella cartella «Players» di Archipelago.\n3. Nel launcher di Archipelago clicca su «Generate»: la partita appare nella cartella «output».\n4. Carica quel file su archipelago.gg («Host Game») e dai indirizzo e porta agli altri.",
    ),
    "ap2_e3": (
        "Rejoins la partie",
        "Join the game",
        "パーティに参加する",
        "Únete a la partida",
        "Entra na partida",
        "Присоединитесь к партии",
        "加入游戏",
        "Tritt der Partie bei",
        "Unisciti alla partita",
    ),
    "ap2_e3_note": (
        "Recopie l'adresse donnée par l'hôte, puis clique sur « Activer », jeu fermé. Lance ensuite le jeu et commence une partie avec le personnage et la difficulté de ton fichier.",
        "Enter the address given by the host, then click \"Enable\" with the game closed. Then start the game and begin with the character and difficulty of your file.",
        "ホストから教わったアドレスを入力し、ゲームを閉じた状態で「有効にする」をクリック。その後ゲームを起動し、ファイルと同じキャラクターと難易度で始めます。",
        "Copia la dirección que te dé el anfitrión y pulsa «Activar» con el juego cerrado. Después abre el juego y empieza con el personaje y la dificultad de tu archivo.",
        "Copia o endereço dado pelo anfitrião e clica em «Ativar», com o jogo fechado. Depois abre o jogo e começa com a personagem e a dificuldade do teu ficheiro.",
        "Введите адрес от организатора и нажмите «Включить» при закрытой игре. Затем запустите игру и начните с персонажем и сложностью из вашего файла.",
        "输入主持人给的地址，在游戏关闭时点击“启用”。然后启动游戏，用文件中的角色和难度开始。",
        "Gib die Adresse vom Host ein und klicke bei geschlossenem Spiel auf „Aktivieren“. Starte dann das Spiel mit der Figur und Schwierigkeit deiner Datei.",
        "Inserisci l'indirizzo dato dall'host e clicca su «Attiva» a gioco chiuso. Poi avvia il gioco e inizia con il personaggio e la difficoltà del tuo file.",
    ),
    "ap2_e3_fait": (
        "C'est prêt : lance le jeu, la connexion se fait toute seule. Tu peux fermer cette application.\nL'adresse a changé ? En jeu, ouvre le menu (F1 au départ), page « Archipelago ». Ou ici, avec « Désactiver ».",
        "All set: start the game, it connects by itself. You can close this app.\nThe address changed? In game, open the menu (F1 by default), \"Archipelago\" page. Or here, with \"Disable\".",
        "準備完了：ゲームを起動すると自動で接続します。このアプリは閉じてもかまいません。\nアドレスが変わったら、ゲーム内メニュー（初期設定は F1）の「Archipelago」ページ、またはここで「無効にする」から変更できます。",
        "Listo: abre el juego y se conecta solo. Puedes cerrar esta aplicación.\n¿Ha cambiado la dirección? En el juego, abre el menú (F1 por defecto), página «Archipelago». O aquí, con «Desactivar».",
        "Está pronto: abre o jogo e a ligação faz-se sozinha. Podes fechar esta aplicação.\nO endereço mudou? No jogo, abre o menu (F1 por predefinição), página «Archipelago». Ou aqui, com «Desativar».",
        "Готово: запустите игру, подключение произойдёт само. Приложение можно закрыть.\nАдрес изменился? В игре откройте меню (по умолчанию F1), страница «Archipelago». Или здесь, кнопкой «Отключить».",
        "一切就绪：启动游戏会自动连接。可以关闭本应用。\n地址变了？在游戏中打开菜单（默认 F1）的“Archipelago”页，或在这里点击“停用”。",
        "Fertig: Starte das Spiel, die Verbindung läuft von allein. Du kannst diese App schließen.\nAdresse geändert? Öffne im Spiel das Menü (Standard: F1), Seite „Archipelago“. Oder hier mit „Deaktivieren“.",
        "Tutto pronto: avvia il gioco, si connette da solo. Puoi chiudere questa app.\nL'indirizzo è cambiato? In gioco apri il menu (F1 di base), pagina «Archipelago». Oppure qui, con «Disattiva».",
    ),
    "ap2_f_titre": (
        "Mon fichier Archipelago",
        "My Archipelago file",
        "自分の Archipelago ファイル",
        "Mi archivo Archipelago",
        "O meu ficheiro Archipelago",
        "Мой файл Archipelago",
        "我的 Archipelago 文件",
        "Meine Archipelago-Datei",
        "Il mio file Archipelago",
    ),
    "ap2_f_sous": (
        "Ces choix servent seulement à Archipelago : ils ne changent rien au mode solo.",
        "These choices are only for Archipelago: they change nothing in solo mode.",
        "この設定は Archipelago 専用です。ソロモードには影響しません。",
        "Estas opciones son solo para Archipelago: no cambian nada en el modo solo.",
        "Estas escolhas servem só para o Archipelago: não mudam nada no modo solo.",
        "Эти настройки только для Archipelago: одиночный режим они не меняют.",
        "这些选择仅用于 Archipelago，不影响单人模式。",
        "Diese Auswahl gilt nur für Archipelago: Am Solomodus ändert sich nichts.",
        "Queste scelte valgono solo per Archipelago: non cambiano nulla in modalità solo.",
    ),
    "ap2_nom": (
        "Nom de joueur",
        "Player name",
        "プレイヤー名",
        "Nombre de jugador",
        "Nome de jogador",
        "Имя игрока",
        "玩家名",
        "Spielername",
        "Nome giocatore",
    ),
    "ap2_perso": (
        "Personnage",
        "Character",
        "キャラクター",
        "Personaje",
        "Personagem",
        "Персонаж",
        "角色",
        "Figur",
        "Personaggio",
    ),
    "ap2_diff": (
        "Difficulté",
        "Difficulty",
        "難易度",
        "Dificultad",
        "Dificuldade",
        "Сложность",
        "难度",
        "Schwierigkeit",
        "Difficoltà",
    ),
    "ap2_nom_note": (
        "16 caractères au plus. Ce nom sera repris tout seul pour rejoindre la partie.",
        "16 characters at most. This name is filled in for you when you join.",
        "16文字まで。参加時に自動で入力されます。",
        "16 caracteres como máximo. Este nombre se rellenará solo al unirte.",
        "16 caracteres no máximo. Este nome é preenchido sozinho ao entrares.",
        "Не более 16 символов. Имя подставится само при подключении.",
        "最多 16 个字符。加入时会自动填写此名字。",
        "Höchstens 16 Zeichen. Der Name wird beim Beitreten automatisch eingetragen.",
        "Massimo 16 caratteri. Il nome verrà inserito da solo quando ti unisci.",
    ),
    "ap2_rapide_note": (
        "Un clic règle toutes les options d'un coup. Tu peux ensuite les changer une par une, plus bas.",
        "One click sets every option at once. You can then change them one by one below.",
        "クリックひとつで全オプションを設定します。その後、下で個別に変更できます。",
        "Un clic ajusta todas las opciones a la vez. Después puedes cambiarlas una a una, más abajo.",
        "Um clique define todas as opções de uma vez. Depois podes mudá-las uma a uma, mais abaixo.",
        "Один клик настраивает сразу все опции. Затем их можно изменить по одной ниже.",
        "一键设置所有选项，之后可在下方逐个修改。",
        "Ein Klick stellt alle Optionen auf einmal ein. Danach kannst du sie unten einzeln ändern.",
        "Un clic imposta tutte le opzioni in una volta. Poi puoi cambiarle una per una, più in basso.",
    ),
    "ap2_d_decouverte": (
        "Malle et armes mélangées, une arme garantie au départ.",
        "Item box and weapons shuffled, one weapon guaranteed at the start.",
        "ボックスと武器をシャッフル、開始時に武器を1つ保証。",
        "Baúl y armas mezclados, un arma garantizada al empezar.",
        "Baú e armas misturados, uma arma garantida no início.",
        "Сундук и оружие перемешаны, одно оружие гарантировано в начале.",
        "道具箱和武器随机，开局保证一把武器。",
        "Kiste und Waffen gemischt, eine Waffe zu Beginn garantiert.",
        "Baule e armi mescolati, un'arma garantita all'inizio.",
    ),
    "ap2_d_classique": (
        "Comme Découverte, avec la gourde, les clés et les objets d'énigme.",
        "Like Discovery, plus the canteen, keys and puzzle items.",
        "「おためし」に水筒・鍵・謎解きアイテムを追加。",
        "Como Descubrimiento, con la cantimplora, las llaves y los objetos de puzle.",
        "Como Descoberta, com o cantil, as chaves e os objetos de enigma.",
        "Как «Знакомство», плюс фляга, ключи и предметы для загадок.",
        "在“入门”基础上加入水壶、钥匙和谜题物品。",
        "Wie Einstieg, dazu Feldflasche, Schlüssel und Rätselobjekte.",
        "Come Scoperta, più la borraccia, le chiavi e gli oggetti enigma.",
    ),
    "ap2_d_chaos": (
        "Presque tout est mélangé, avec des options dangereuses.",
        "Almost everything is shuffled, dangerous options included.",
        "ほぼすべてをシャッフル。危険なオプションも含みます。",
        "Casi todo mezclado, con opciones peligrosas.",
        "Quase tudo misturado, com opções perigosas.",
        "Перемешано почти всё, включая опасные опции.",
        "几乎全部随机，包含危险选项。",
        "Fast alles gemischt, gefährliche Optionen inklusive.",
        "Quasi tutto mescolato, comprese le opzioni pericolose.",
    ),
    "ap2_options": (
        "Toutes les options",
        "All options",
        "すべてのオプション",
        "Todas las opciones",
        "Todas as opções",
        "Все опции",
        "全部选项",
        "Alle Optionen",
        "Tutte le opzioni",
    ),
    "ap2_rapide": (
        "Départ rapide",
        "Quick start",
        "かんたん設定",
        "Inicio rápido",
        "Início rápido",
        "Быстрый старт",
        "快速开始",
        "Schnellstart",
        "Avvio rapido",
    ),
    "ap2_copier": (
        "Copier mes options solo",
        "Copy my solo options",
        "ソロの設定をコピー",
        "Copiar mis opciones de solo",
        "Copiar as minhas opções solo",
        "Взять мои одиночные опции",
        "复制我的单人选项",
        "Meine Solo-Optionen übernehmen",
        "Copia le mie opzioni solo",
    ),
    "ap2_copie": (
        "Options solo copiées, sauf celles qui n'existent pas dans Archipelago.",
        "Solo options copied, except those that do not exist in Archipelago.",
        "ソロの設定をコピーしました（Archipelago にないものを除く）。",
        "Opciones de solo copiadas, salvo las que no existen en Archipelago.",
        "Opções solo copiadas, exceto as que não existem no Archipelago.",
        "Одиночные опции скопированы, кроме тех, которых нет в Archipelago.",
        "已复制单人选项（Archipelago 中没有的除外）。",
        "Solo-Optionen übernommen, außer denen, die es in Archipelago nicht gibt.",
        "Opzioni solo copiate, tranne quelle che non esistono in Archipelago.",
    ),
    "ap2_solo": (
        "Seulement en solo : portes aléatoires, fin garantie, sans logique, et le choix des armes, clés et objets d'énigme un par un.",
        "Solo only: random doors, guaranteed ending, no logic, and picking weapons, keys and puzzle items one by one.",
        "ソロ専用：ドアのランダム化、クリア保証、ロジックなし、武器・鍵・謎解きアイテムの個別選択。",
        "Solo en modo solo: puertas aleatorias, final garantizado, sin lógica y elegir armas, llaves y objetos de puzle uno a uno.",
        "Só no modo solo: portas aleatórias, final garantido, sem lógica e escolher armas, chaves e objetos de enigma um a um.",
        "Только в одиночном режиме: случайные двери, гарантированный финал, без логики и выбор оружия, ключей и предметов по одному.",
        "仅限单人：随机门、保证通关、无逻辑，以及逐个选择武器、钥匙和谜题物品。",
        "Nur im Solomodus: zufällige Türen, garantiertes Ende, ohne Logik sowie Waffen, Schlüssel und Rätselobjekte einzeln wählen.",
        "Solo in modalità solo: porte casuali, finale garantito, senza logica e scelta di armi, chiavi e oggetti enigma uno per uno.",
    ),
    "ap2_generer": (
        "Générer mon .yaml",
        "Generate my .yaml",
        "自分の .yaml を生成",
        "Generar mi .yaml",
        "Gerar o meu .yaml",
        "Создать мой .yaml",
        "生成我的 .yaml",
        "Meine .yaml erstellen",
        "Genera il mio .yaml",
    ),
    "ap2_fermer": (
        "Fermer",
        "Close",
        "閉じる",
        "Cerrar",
        "Fechar",
        "Закрыть",
        "关闭",
        "Schließen",
        "Chiudi",
    ),
    "ap2_n_armes": (
        "Les armes de base du jeu sont mélangées avec les objets de tous les joueurs.",
        "The game's basic weapons are shuffled with every player's items.",
        "ゲームの基本武器が全プレイヤーのアイテムと混ざります。",
        "Las armas básicas del juego se mezclan con los objetos de todos los jugadores.",
        "As armas básicas do jogo são misturadas com os objetos de todos os jogadores.",
        "Основное оружие игры перемешивается с предметами всех игроков.",
        "游戏的基础武器会与所有玩家的物品混合。",
        "Die Grundwaffen des Spiels werden mit den Gegenständen aller Spieler gemischt.",
        "Le armi base del gioco vengono mescolate con gli oggetti di tutti i giocatori.",
    ),
    "ap2_n_cles": (
        "Les clés du manoir, de la résidence et du labo sont mélangées avec les objets de tous les joueurs. La partie reste toujours finissable.",
        "The mansion, residence and lab keys are shuffled with every player's items. The game can always be finished.",
        "洋館・寄宿舎・研究所の鍵が全プレイヤーのアイテムと混ざります。必ずクリアできます。",
        "Las llaves de la mansión, la residencia y el laboratorio se mezclan con los objetos de todos. La partida siempre se puede terminar.",
        "As chaves da mansão, da residência e do laboratório são misturadas com os objetos de todos. A partida pode sempre ser terminada.",
        "Ключи особняка, общежития и лаборатории перемешиваются с предметами всех игроков. Партию всегда можно пройти.",
        "洋馆、宿舍和研究所的钥匙会与所有玩家的物品混合。游戏始终可以通关。",
        "Die Schlüssel von Villa, Wohnhaus und Labor werden mit den Gegenständen aller Spieler gemischt. Die Partie bleibt immer schaffbar.",
        "Le chiavi della villa, della residenza e del laboratorio vengono mescolate con gli oggetti di tutti. La partita si può sempre finire.",
    ),
    "ap2_n_enigmes": (
        "Les objets d'énigme (manivelles, masques, batterie…) sont mélangés avec les objets de tous les joueurs. La partie reste toujours finissable.",
        "Puzzle items (cranks, masks, battery…) are shuffled with every player's items. The game can always be finished.",
        "謎解きアイテム（クランク、仮面、バッテリーなど）が全プレイヤーのアイテムと混ざります。必ずクリアできます。",
        "Los objetos de puzle (manivelas, máscaras, batería…) se mezclan con los de todos los jugadores. La partida siempre se puede terminar.",
        "Os objetos de enigma (manivelas, máscaras, bateria…) são misturados com os de todos os jogadores. A partida pode sempre ser terminada.",
        "Предметы для загадок (рукоятки, маски, батарея…) перемешиваются с предметами всех игроков. Партию всегда можно пройти.",
        "谜题物品（曲柄、面具、电池等）会与所有玩家的物品混合。游戏始终可以通关。",
        "Rätselobjekte (Kurbeln, Masken, Batterie…) werden mit den Gegenständen aller Spieler gemischt. Die Partie bleibt immer schaffbar.",
        "Gli oggetti enigma (manovelle, maschere, batteria…) vengono mescolati con quelli di tutti i giocatori. La partita si può sempre finire.",
    ),
    "ap2_n_ennemis": (
        "Mélange les ennemis de ta partie. Il faut leurs fichiers (bouton ci-dessous) avant de jouer : sans eux, les ennemis d'origine restent.",
        "Shuffles the enemies in your game. Their files are needed before you play (button below): without them, the original enemies stay.",
        "自分のゲームの敵を入れ替えます。プレイ前に敵のファイルが必要です（下のボタン）。ない場合は元の敵のままです。",
        "Mezcla los enemigos de tu partida. Necesitas sus archivos antes de jugar (botón de abajo): sin ellos, se quedan los originales.",
        "Mistura os inimigos da tua partida. Precisas dos ficheiros deles antes de jogar (botão abaixo): sem eles, ficam os originais.",
        "Перемешивает врагов в вашей игре. До начала нужны их файлы (кнопка ниже): без них останутся обычные враги.",
        "随机化你游戏中的敌人。开始前需要敌人文件（下方按钮）；没有则保留原版敌人。",
        "Mischt die Gegner in deinem Spiel. Vor dem Spielen brauchst du ihre Dateien (Schaltfläche unten): Ohne sie bleiben die Originalgegner.",
        "Mescola i nemici della tua partita. Prima di giocare servono i loro file (pulsante sotto): senza, restano i nemici originali.",
    ),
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
