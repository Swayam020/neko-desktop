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
    property real t: 0                                  // seconds, drives the cloud drift

    NumberAnimation on t { from: 0; to: 3600; duration: 3600000; loops: Animation.Infinite }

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
            x: ((((c[2] + root.t * c[4]) % span) + span) % span - sourceSize.width * c[1]) * root.dot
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
            x: baseX; y: baseY; opacity: 0
            SequentialAnimation {
                running: true; loops: Animation.Infinite
                PauseAnimation { duration: index * 1100 }
                ParallelAnimation {
                    NumberAnimation { target: z; property: "opacity"; from: 0; to: 1; duration: 700 }
                    NumberAnimation { target: z; property: "y"; from: z.baseY; to: z.baseY - 6 * root.dot; duration: 3300 }
                    SequentialAnimation {
                        PauseAnimation { duration: 2000 }
                        NumberAnimation { target: z; property: "opacity"; to: 0; duration: 1300 }
                    }
                }
                PauseAnimation { duration: (2 - index) * 1100 }
            }
        }
    }
}
