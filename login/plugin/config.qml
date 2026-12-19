// Settings page (System Settings > Login Screen / Screen Locking): which cat pose to show.
import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

Kirigami.FormLayout {
    property string cfg_mode

    QQC2.ComboBox {
        Kirigami.FormData.label: "Cat:"
        model: [{ text: "Sitting (login)", value: "login" }, { text: "Napping (lock)", value: "lock" }]
        textRole: "text"; valueRole: "value"
        currentIndex: indexOfValue(cfg_mode)
        onActivated: cfg_mode = currentValue
    }
}
