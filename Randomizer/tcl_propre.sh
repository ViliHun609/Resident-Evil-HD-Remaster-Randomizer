# À charger (« set -- python dossier », puis « . ./tcl_propre.sh ») avant PyInstaller. Il embarque tout le dossier de Tcl, extensions d'autres logiciels
# comprises : sur Arch, celle de graphviz (libtcldot) ajoutait à elle seule 45 bibliothèques (vidéo, images…).
# On lui donne donc une copie de ce dossier sans les sous-dossiers qui contiennent une bibliothèque (.so).
# $1 : le Python qui construit ; $2 : le dossier de la copie (refait à chaque fois).
TCL_LIBRARY="$("$1" -c 'import tkinter; print(tkinter.Tcl().eval("info library"))')"
TK_LIBRARY="$("$1" -c 'import os, sys, tkinter; d = sys.argv[1]; print(os.path.join(os.path.dirname(d), "tk" + str(tkinter.TkVersion)))' "$TCL_LIBRARY")"
if [ -f "$TCL_LIBRARY/init.tcl" ] && [ -f "$TK_LIBRARY/tk.tcl" ]; then
    rm -rf "$2"
    mkdir -p "$2"
    cp -RL "$TCL_LIBRARY" "$2/tcl"
    cp -RL "$TK_LIBRARY" "$2/tk"
    find "$2/tcl" -mindepth 2 -name '*.so*' | while IFS= read -r so; do rm -rf "$(dirname "$so")"; done
    TCL_LIBRARY="$2/tcl"
    TK_LIBRARY="$2/tk"
    export TCL_LIBRARY TK_LIBRARY
else
    unset TCL_LIBRARY TK_LIBRARY            # dossiers inhabituels : PyInstaller les cherche lui-même
fi
