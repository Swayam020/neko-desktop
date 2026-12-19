// Neko Clock: the time and the date as two pills (colours from the Neko mockup, previews/desktop-looks.pdf).
// Click opens Plasma's own month calendar.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.calendar as PlasmaCalendar

PlasmoidItem {
    id: root

    property date now: new Date()

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: compactRepresentation
    toolTipMainText: Qt.formatDate(now, "dddd d MMMM yyyy")

    // Ticks every second but only updates on a new minute; a 1 s tick also catches up at once after suspend.
    Timer {
        interval: 1000; repeat: true; running: true; triggeredOnStart: true
        onTriggered: {
            const d = new Date();
            if (d.getMinutes() !== root.now.getMinutes() || d.getHours() !== root.now.getHours() || d.getDate() !== root.now.getDate())
                root.now = d;
        }
    }

    component Pill: Rectangle {
        property alias text: label.text
        property alias textColor: label.color
        property alias font: label.font
        Layout.alignment: Qt.AlignVCenter
        implicitHeight: Math.min(40, parent.height)
        implicitWidth: label.implicitWidth + 32
        radius: height / 2
        Text {
            id: label
            anchors.centerIn: parent
            font.pixelSize: 19   // 19 Dec: 16 looked small next to the 40 px app icons
        }
    }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: row.implicitWidth
        Layout.preferredWidth: row.implicitWidth
        onClicked: root.expanded = !root.expanded

        RowLayout {
            id: row
            anchors { top: parent.top; bottom: parent.bottom; horizontalCenter: parent.horizontalCenter }
            spacing: 6
            Pill {
                color: "#E4EDF1"; textColor: "#5D6A6C"
                font.family: "JetBrainsMono Nerd Font"
                text: "\u{F0954} " + Qt.formatTime(root.now, "HH:mm")
            }
            Pill {
                color: "#DCEBD8"; textColor: "#2C742C"
                text: Qt.formatDate(root.now, "ddd d MMM")
            }
        }
    }

    fullRepresentation: PlasmaCalendar.MonthView {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 22
        Layout.preferredHeight: Kirigami.Units.gridUnit * 22
        today: root.now
    }
}
