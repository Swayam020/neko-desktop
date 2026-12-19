/*
 * Neko Pixel Plasma splash (after login). Cloud field; the pixel cat from the boot splash turns round,
 * OKAERI, and the paw trail fills as Plasma starts. Art is 1 px per pixel, scaled by a whole number, smooth off.
 */
import QtQuick

Rectangle {
    id: root
    color: "#E4EDF1"
    property int stage
    readonly property int s: Math.max(4, Math.round(height / 77))      // 14 on a 1080 p screen
    readonly property real u: height / 1080                             // layout unit
    property int lit: 0

    // the paws walk one step every 150 ms, as far as the startup stage allows
    Timer {
        interval: 150; repeat: true; running: true
        onTriggered: if (root.lit < Math.min(10, 3 + root.stage * 2)) root.lit++
    }

    Image {
        id: cat
        source: turned.done ? "images/cat-front.png" : "images/cat-back.png"   // the cat turns round after a beat
        smooth: false
        width: sourceSize.width * root.s; height: sourceSize.height * root.s
        anchors.horizontalCenter: parent.horizontalCenter
        y: 250 * root.u
    }
    Timer { id: turned; property bool done: false; interval: 1000; running: true; onTriggered: done = true }

    Image {
        source: "images/okaeri.png"; smooth: false
        width: sourceSize.width * Math.round(root.s * 10 / 14); height: sourceSize.height * Math.round(root.s * 10 / 14)
        anchors.horizontalCenter: parent.horizontalCenter
        y: 600 * root.u
    }
    Text {
        text: "welcome back, swayam"
        font.family: "Noto Sans"; font.pixelSize: 30 * root.u
        color: "#5D6A6C"
        anchors.horizontalCenter: parent.horizontalCenter
        y: 700 * root.u
    }

    Row {
        id: trail
        readonly property int ps: Math.max(2, Math.round(root.s * 8 / 14))
        anchors.horizontalCenter: parent.horizontalCenter
        y: 840 * root.u
        spacing: 130 * root.u - ps * 11
        Repeater {
            model: 10
            Image {
                source: "images/paw.png"; smooth: false
                width: sourceSize.width * trail.ps; height: sourceSize.height * trail.ps
                transform: Translate { y: index % 2 == 0 ? 70 * root.u : 0 }
                opacity: index < root.lit ? 1 : 0.18
                Behavior on opacity { NumberAnimation { duration: 120 } }
            }
        }
    }

    onStageChanged: if (stage == 5) fadeOut.running = true      // as Breeze: stage 5 = desktop is ready
    OpacityAnimator on opacity { from: 0; to: 1; duration: 250; running: true }
    OpacityAnimator { id: fadeOut; target: root; from: 1; to: 0; duration: 300; easing.type: Easing.InOutQuad }
}
