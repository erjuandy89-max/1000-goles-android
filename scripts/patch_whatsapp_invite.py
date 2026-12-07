#!/usr/bin/env python3
"""Patch the unpacked Revision 19 Android app, preserving its original ZIP."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
java = root / "app/src/main/java/com/erjuandy/goles1000/MainActivity.java"
gradle = root / "app/build.gradle"
source = java.read_text(encoding="utf-8")
build = gradle.read_text(encoding="utf-8")

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit("Unexpected source: " + old[:100])
    return text.replace(old, new, 1)

source = replace_once(source,
    '                if (!request.isForMainFrame()) return false;',
    '''                if (!request.isForMainFrame()) return false;
                if ("milgoles".equalsIgnoreCase(target.getScheme())
                        && "invite-whatsapp".equalsIgnoreCase(target.getHost())) {
                    Uri origin = Uri.parse(view.getUrl() == null ? "" : view.getUrl());
                    if ("online".equals(currentMode) && view == web
                            && "https".equals(origin.getScheme())
                            && Uri.parse(ONLINE_URL).getHost().equalsIgnoreCase(origin.getHost())
                            && origin.getPort() == -1) {
                        shareOnlineRoom(true);
                    }
                    return true;
                }''')
source = replace_once(source,
    '                    applyGlobalOnlineTheme(view);',
    '''                    applyGlobalOnlineTheme(view);
                    installWhatsAppInvite(view);''')
source = replace_once(source,
    '    private void shareOnlineRoom() {',
    '''    /** Delegate only the online invitation button to Android; no exposed JS bridge. */
    private void installWhatsAppInvite(WebView view) {
        String js = "(function(){" +
                "if(window.location.origin!==" + JSONObject.quote(ONLINE_URL) + ")return;" +
                "if(window.__golesNativeInvite)return;window.__golesNativeInvite=true;" +
                "document.addEventListener('click',function(e){" +
                "var b=e.target&&e.target.closest?e.target.closest('#online-copy'):null;" +
                "if(!b)return;e.preventDefault();e.stopImmediatePropagation();" +
                "window.location.href='milgoles://invite-whatsapp';" +
                "},true);})();";
        view.evaluateJavascript(js, null);
    }

    private void shareOnlineRoom() {
        shareOnlineRoom(false);
    }

    private void shareOnlineRoom(boolean directWhatsApp) {''')
source = replace_once(source,
    '                        + shareUrl + "#sala=" + code;',
    '                        + shareUrl + "#sala=" + code + "\\nCódigo de sala: " + code;')
source = replace_once(source,
    '''            Intent send = new Intent(Intent.ACTION_SEND);''',
    '''            if (directWhatsApp && !code.matches("[A-HJ-NP-Z2-9]{6}")) {
                Toast.makeText(this, "Crea una sala antes de invitar", Toast.LENGTH_SHORT).show();
                return;
            }
            Intent send = new Intent(Intent.ACTION_SEND);''')
source = replace_once(source,
    '            startActivity(Intent.createChooser(send, "Compartir por WhatsApp u otra aplicación"));',
    '''            if (directWhatsApp) {
                for (String packageName : new String[]{"com.whatsapp", "com.whatsapp.w4b"}) {
                    try {
                        startActivity(new Intent(send).setPackage(packageName));
                        return;
                    } catch (ActivityNotFoundException | SecurityException ignored) {
                        // Try WhatsApp Business, then Android's standard share sheet.
                    }
                }
            }
            try {
                startActivity(Intent.createChooser(send, "Compartir invitación"));
            } catch (ActivityNotFoundException ignored) {
                Toast.makeText(this, "No hay aplicación para compartir", Toast.LENGTH_SHORT).show();
            }''')
build = replace_once(build, 'versionCode 22', 'versionCode 38')
build = replace_once(build, "versionName '1.0.2'", "versionName '1.0.18'")
java.write_text(source, encoding="utf-8")
gradle.write_text(build, encoding="utf-8")
print("OK: WhatsApp directo, selector alternativo, versión 1.0.18 (38)")
