# Avola Starhaven apps

Three apps by Markus Peter, in their versions for Avola Starhaven (Hyprland). The KDE versions live in
[Linux-Apps](https://github.com/Markus-Peter/Linux-Apps) and are developed separately; these were copied
from its commit `91c1308`.

| App | Folder | What it does |
|---|---|---|
| SLIDE | `bootc-image-switcher/` | shows, updates and switches the system images on the machine |
| PTLA-portal | `ptla/` | one place to find, add and remove apps |
| PLUG | `app-plug/` | plugs or unplugs each app's internet access; off until you switch it on |

Different from the KDE versions:

- PTLA uses kitty instead of Konsole and changes the icon theme through the desktop's own setting.
- PLUG's strip and pop-up are part of the Avola shell. Its engine also finds programs started over D-Bus,
  which Hyprland desktops keep one folder deeper.

The image builds these folders at one fixed commit.
