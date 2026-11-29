"""Install instructions for the tools listed on the karazuri homepage."""

from html import escape
from pathlib import Path

ICONS = Path(__file__).resolve().parent.parent / "public" / "tool-icons"


ORG = "https://github.com/karazuri"


def variant_files(path):
    return [(variant.capitalize(), path.format(variant)) for variant in ("umi", "yoru", "kami")]


def extras(anchor, name, steps="", files=()):
    return (name, f"{ORG}/extras#{anchor}", steps, files)


VSIX = [("Download VSIX", "karazuri.vsix")]
VSIX_STEPS = "Run Extensions: Install from VSIX… from the Command Palette, then choose a karazuri variant."
OPENCODE_FILES = [
    ("1.x", variant_files("opencode/karazuri-{}.json")),
    ("2.x", variant_files("opencode/v2/karazuri-{}.json")),
]

GROUPS = [
    ("Editors", [
        ("Neovim", f"{ORG}/nvim#installation", "", ()),
        ("VS Code", f"{ORG}/vscode#how-to-use", VSIX_STEPS, VSIX),
        ("Cursor", f"{ORG}/vscode#how-to-use", VSIX_STEPS, VSIX),
        ("VSCodium", f"{ORG}/vscode#how-to-use", VSIX_STEPS, VSIX),
        ("Zed", f"{ORG}/zed#how-to-use",
         "Copy the theme file to ~/.config/zed/themes/ on macOS or Linux. Restart Zed and open the theme selector.",
         [("Download theme", "zed/karazuri.json")]),
        extras("jetbrains-ides", "JetBrains IDEs",
               "In IntelliJ Platform 2024.3 or later, open Settings → Plugins → Install Plugin from Disk…, select the JAR, and restart if prompted.",
               [("Download plugin", "jetbrains/karazuri.jar")]),
        extras("helix", "Helix"),
        extras("sublime-text", "Sublime Text"),
        ("Obsidian", f"{ORG}/obsidian#how-to-use",
         "Open Settings → Appearance, select Manage next to Themes, search for karazuri and choose Install and use. Or copy theme.css and manifest.json into .obsidian/themes/karazuri in your vault.",
         [("theme.css", "obsidian/theme.css"), ("manifest.json", "obsidian/manifest.json")]),
    ]),
    ("Agents", [
        ("T3 Code", f"{ORG}/t3code#how-to-use",
         "Copy a theme file to ~/.t3/userdata/themes/ and select it in Settings. Both themes use Kami in light mode.",
         [("Umi + Kami", "t3code/karazuri.json"), ("Yoru + Kami", "t3code/karazuri-yoru.json")]),
        extras("opencode", "OpenCode",
               "Check opencode --version and choose the matching file. Copy it to ~/.config/opencode/themes/, restart, and run /themes.",
               OPENCODE_FILES),
        extras("codex-cli", "Codex CLI",
               "Copy the file into the themes directory under CODEX_HOME (defaults to ~/.codex), then run /theme. Set the same variant in your terminal to match the rest of the session.",
               variant_files("tmtheme/karazuri-{}.tmTheme")),
        extras("claude-code", "Claude Code",
               "Copy the file into ~/.claude/themes/ and choose it with /theme. Set your terminal to the same variant for the background.",
               variant_files("claude-code/karazuri-{}.json")),
        extras("pi", "Pi",
               "Copy the file into ~/.pi/agent/themes/, restart or run /reload, then pick Theme in /settings. Your terminal supplies the session background.",
               variant_files("pi/karazuri-{}.json")),
    ]),
    ("Browsers", [
        ("Zen Browser", f"{ORG}/zen#how-to-use",
         "For the Zen Mod with a variant setting, follow the install guide. Or copy a file into the chrome folder of your Zen profile as userChrome.css and set toolkit.legacyUserProfileCustomizations.stylesheets to true in about:config.",
         [("Umi + Kami", "zen/karazuri.css"), ("Yoru + Kami", "zen/karazuri-yoru.css"),
          ("Umi", "zen/karazuri-umi.css"), ("Kami", "zen/karazuri-kami.css")]),
        ("Firefox", f"{ORG}/firefox#how-to-use", "", ()),
    ]),
    ("Terminals", [
        extras("ghostty", "Ghostty"),
        extras("kitty", "kitty"),
        extras("wezterm", "WezTerm"),
        extras("alacritty", "Alacritty"),
        extras("iterm2", "iTerm2"),
        extras("terminalapp", "Terminal.app",
               "Double-click a .terminal file to import it, then choose it in Terminal → Settings → Profiles and click Default.",
               variant_files("terminal-app/karazuri-{}.terminal")),
        extras("warp", "Warp"),
        extras("rio", "Rio"),
        extras("foot", "foot"),
        extras("ptyxis", "Ptyxis"),
        extras("gnome-terminal", "GNOME Terminal"),
        extras("konsole", "Konsole"),
        extras("windows-terminal", "Windows Terminal",
               r"Put karazuri.json in the karazuri folder under %LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments. Restart Windows Terminal and choose a Color scheme under a profile’s Appearance.",
               [("Download schemes", "windows-terminal/karazuri.json")]),
    ]),
    ("Command line", [
        extras("tmux", "tmux"),
        extras("zellij", "zellij"),
        extras("fish", "fish"),
        extras("starship", "Starship"),
        extras("fzf", "fzf"),
        extras("lazygit", "lazygit"),
        extras("yazi", "Yazi"),
        extras("btop", "btop"),
        extras("k9s", "k9s"),
        extras("vivid", "vivid"),
        extras("delta", "delta"),
        extras("bat", "bat"),
    ]),
    ("Linux desktop", [
        extras("hyprland", "Hyprland"),
        extras("waybar", "Waybar"),
        extras("rofi", "rofi"),
        extras("wofi", "wofi"),
    ]),
    ("Apps", [
        extras("raycast", "Raycast"),
        extras("spicetify", "Spicetify"),
        extras("discord", "Discord"),
    ]),
]


def download_links(files):
    links = []
    for label, path in files:
        if isinstance(path, list):
            links.append(f'<div class="download-version"><span>{escape(label)}</span>{download_links(path)}</div>')
        else:
            links.append(f'<a href="downloads/{escape(path)}" download>{escape(label)}</a>')
    return "\n".join(links)


def render_tools():
    """Keep the directory visible and usable on a static page with no scripts."""
    groups = []
    for title, tools in GROUPS:
        rows = []
        for name, guide, steps, files in tools:
            slug = name.lower().replace(" ", "-").replace(".", "-")
            action = f'<a href="{escape(guide)}" aria-label="{escape(name)} install guide">Install guide</a>'
            extension = "png" if (ICONS / f"{slug}.png").exists() else "svg"
            icon = f'<img class="tool-icon" src="tool-icons/{slug}.{extension}" alt="" width="24" height="24" loading="lazy">'
            information = f'<span class="tool-name">{icon}{escape(name)}</span>'
            if files:
                row = (
                    f'<details><summary class="tool-row">{information}<span class="install-action">Install</span></summary>'
                    f'<div class="install-steps"><p>{escape(steps)}</p><div class="download-links">'
                    f'{download_links(files)}</div>{action}</div></details>'
                )
            else:
                row = f'<div class="tool-row">{information}{action}</div>'
            rows.append(f'<li class="tool" id="install-{slug}">{row}</li>')
        groups.append(f'<section class="tool-group"><h3>{escape(title)}</h3><ul>\n'
                      + "\n".join(rows) + "\n</ul></section>")
    return "\n".join(groups)
