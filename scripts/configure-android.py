import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ANDROID = ROOT / "android"
ANDROID_NS = "http://schemas.android.com/apk/res/android"
ET.register_namespace("android", ANDROID_NS)


def main():
    config = json.loads((ROOT / "capacitor.config.json").read_text(encoding="utf-8"))
    app_id = config["appId"]
    if not re.fullmatch(r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)+", app_id):
        raise ValueError(f"Invalid Android application ID: {app_id}")

    manifest_path = ANDROID / "app" / "src" / "main" / "AndroidManifest.xml"
    tree = ET.parse(manifest_path)
    manifest = tree.getroot()
    activity = next(
        (
            item
            for item in manifest.findall("application/activity")
            if item.get(f"{{{ANDROID_NS}}}name", "").endswith("MainActivity")
        ),
        None,
    )
    if activity is None:
        raise RuntimeError("Could not find the generated Capacitor MainActivity manifest entry")
    activity.set(f"{{{ANDROID_NS}}}screenOrientation", "portrait")
    tree.write(manifest_path, encoding="utf-8", xml_declaration=True)

    package_path = Path(*app_id.split("."))
    activity_path = ANDROID / "app" / "src" / "main" / "java" / package_path / "MainActivity.java"
    activity_path.parent.mkdir(parents=True, exist_ok=True)
    activity_path.write_text(
        f"""package {app_id};

import android.os.Bundle;
import android.view.View;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    public void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        applyImmersiveMode();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {{
            applyImmersiveMode();
        }}
    }}

    private void applyImmersiveMode() {{
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                | View.SYSTEM_UI_FLAG_FULLSCREEN
                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
        );
    }}
}}
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
