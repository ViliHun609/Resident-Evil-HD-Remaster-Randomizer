/* Plus de 120 images par seconde (demandé par ViliHun609, 30/12/2026 : écrans 144 et 165 Hz).
 *
 * En « variable », le jeu attend que 1/120 s soit passée depuis l'image d'avant : xmm1 = [horloge+38] / [horloge+3C], où
 * +3C vaut 120. Quand il vaut 120, on met cette attente à 0 et c'est LimiteImages (messages_jeu.c) qui règle la cadence.
 * Les vidéos restent en « variable » avec leur propre valeur, 30 : on n'y touche pas, ni aux modes 30 et 60.
 *
 * L'endroit et l'idée viennent de ResidentEvil.FusionFix (ThirteenAG et contributeurs, GPLv3, FrameRate.ixx de
 * https://github.com/ThirteenAG/WidescreenFixesPack). Écrit ici autrement : une seule instruction du jeu est remplacée
 * (divss, 5 octets) par un appel de même taille. Deux versions du code selon l'édition du jeu : horloge dans EBX ou EBP.
 */
#ifndef IMAGES_SECONDE_H
#define IMAGES_SECONDE_H
#include <windows.h>
#include <string.h>

#define IPS_DECALAGE 5                  /* divss, après le movss du motif */

/* L'instruction remplacée, puis xmm1 = 0 si la cadence visée est 120.0f (0x42F00000). Drapeaux du processeur gardés. */
#define IPS_RELAIS(nom, reg)                                  \
    static void __attribute__((naked, used)) nom(void)        \
    {                                                         \
        __asm__("divss 0x3c(%" reg "), %xmm1\n\t"             \
                "pushfl\n\t"                                  \
                "cmpl $0x42F00000, 0x3c(%" reg ")\n\t"        \
                "jne 1f\n\t"                                  \
                "xorps %xmm1, %xmm1\n"                        \
                "1: popfl\n\t"                                \
                "ret");                                       \
    }
IPS_RELAIS(ips_relais_ebx, "ebx")
IPS_RELAIS(ips_relais_ebp, "ebp")

typedef struct { const char *octets; int taille, libre; void (*relais)(void); } MotifIps;   /* libre : octet quelconque */

static const MotifIps g_motifs_ips[] = {
    { "\xF3\x0F\x10\x4B\x38\xF3\x0F\x5E\x4B\x3C\x66\x0F\x5A\xC0\xF3\x0F\x11\x4C\x24\x00\xF3\x0F\x5C\xC8", 24, 19, ips_relais_ebx },
    { "\xF3\x0F\x10\x4D\x38\xF3\x0F\x5E\x4D\x3C\xF2\x0F\x59\x44\x24\x00\x0F\x28\xD1", 19, 15, ips_relais_ebp },
};

/* Cherche le code dans [debut, debut + taille[. Renvoie son adresse s'il y est une seule fois, NULL sinon. */
static BYTE *ips_chercher(BYTE *debut, SIZE_T taille, const MotifIps **motif, int *trouves)
{
    BYTE *endroit = NULL;
    SIZE_T i;
    int m, k;
    *trouves = 0;
    for (i = 0; i + 24 <= taille; i++) {
        if (debut[i] != 0xF3 || debut[i + 1] != 0x0F || debut[i + 2] != 0x10) continue;
        for (m = 0; m < (int)(sizeof g_motifs_ips / sizeof *g_motifs_ips); m++) {
            const MotifIps *p = &g_motifs_ips[m];
            for (k = 0; k < p->taille && (k == p->libre || debut[i + k] == (BYTE)p->octets[k]); k++) ;
            if (k < p->taille) continue;
            endroit = debut + i;
            *motif = p;
            ++*trouves;
        }
    }
    return *trouves == 1 ? endroit : NULL;
}

/* Remplace divss par « call relais ». Le jeu tourne déjà : ses deux premiers octets deviennent d'abord un saut sur place (EB FE),
 * où il patiente au pire un instant, et le vrai code n'y revient qu'une fois la suite écrite. */
static int ips_poser(BYTE *endroit, const MotifIps *motif)
{
    BYTE *p = endroit + IPS_DECALAGE, appel[5] = { 0xE8 };
    DWORD ancienne, inutile;
    LONG saut = (LONG)((BYTE *)motif->relais - (p + 5));
    memcpy(appel + 1, &saut, 4);
    if (!VirtualProtect(p, 5, PAGE_EXECUTE_READWRITE, &ancienne)) return 0;
    *(volatile WORD *)p = 0xFEEB;
    FlushInstructionCache(GetCurrentProcess(), p, 5);
    p[2] = appel[2];
    p[3] = appel[3];
    p[4] = appel[4];
    MemoryBarrier();
    *(volatile WORD *)p = (WORD)(appel[0] | appel[1] << 8);
    FlushInstructionCache(GetCurrentProcess(), p, 5);
    VirtualProtect(p, 5, ancienne, &inutile);
    return 1;
}
#endif
