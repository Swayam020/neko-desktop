// Neko Pixel Sky: login + lock background. Generated into the package by build.py (@...@ filled in there).
// Everything sits on a 640x360 dot grid anchored bottom-right; 1 dot = round(height / 360) px, so pixels stay crisp.
import QtQuick
import org.kde.plasma.plasmoid

WallpaperItem {
    id: root
    accentColor: "@SKY@"
    readonly property bool lock: root.configuration.mode === "lock"
    readonly property int dot: Math.max(1, Math.round(height / 360))
    readonly property real gridW: width / dot          // dots across this screen (640 on 16:9)
    // One 4 Hz tick drives everything, and positions snap to whole dots. A frame animation repainted both screens
    // 60x a second for as long as the screen stayed locked, though a cloud only moves one dot every 2-4 s (19 Dec).
    property int tick: 0
    readonly property real t: tick / 4                   // seconds, drives the cloud drift
    Timer { interval: 250; repeat: true; running: true; onTriggered: root.tick = (root.tick + 1) % 14400 }

    Rectangle { anchors.fill: parent; color: "@SKY@" }

    // clouds: [sprite, dots per pixel, x, y, drift in dots/s]; bigger = nearer = faster
    Repeater {
        model: [[0, 3, 30, 40, .5], [1, 3, 480, 67, .5], [2, 3, 110, 187, .45],
                [0, 2, 510, 200, .3], [2, 2, 417, 140, .3], [1, 2, 40, 277, .25]]
        Image {
            readonly property var c: modelData
            source: Qt.resolvedUrl("../images/cloud" + c[0] + ".png")
            smooth: false
            width: sourceSize.width * c[1] * root.dot; height: sourceSize.height * c[1] * root.dot
            readonly property real span: root.gridW + sourceSize.width * c[1]
            x: Math.floor((((c[2] + root.t * c[4]) % span) + span) % span - sourceSize.width * c[1]) * root.dot
            y: root.height - (360 - c[3]) * root.dot
        }
    }

    Image {   // cloud bank + cat (+ paw trail on the login screen)
        source: Qt.resolvedUrl("../images/ground-" + (root.lock ? "lock" : "login") + ".png")
        smooth: false
        width: 640 * root.dot; height: 360 * root.dot
        anchors.right: parent.right; anchors.bottom: parent.bottom
    }

    Repeater {   // Zzz while the cat naps (lock screen only)
        model: root.lock ? 3 : 0
        Image {
            id: z
            source: Qt.resolvedUrl("../images/zed.png")
            smooth: false
            readonly property int s: 2 + index
            width: sourceSize.width * s * root.dot; height: sourceSize.height * s * root.dot
            readonly property real baseX: root.width - (640 - @ZX@ - index * 14) * root.dot
            readonly property real baseY: root.height - (360 - @ZY@ + index * 22) * root.dot
            // 5.5 s cycle, staggered 1.1 s per Z: fade in 0.7 s, rise 6 dots over 3.3 s, fade out from 2 s, in quarter steps
            readonly property int p: ((root.tick * 250 - index * 1100) % 5500 + 5500) % 5500
            x: baseX
            y: baseY - Math.min(6, Math.floor(6 * p / 3300)) * root.dot
            opacity: p >= 3300 ? 0 : p < 700 ? Math.round(4 * p / 700) / 4
                     : p < 2000 ? 1 : Math.round(4 * (1 - (p - 2000) / 1300)) / 4
        }
    }
}
