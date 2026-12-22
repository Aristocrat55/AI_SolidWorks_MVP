import pythoncom
import win32com.client


class SolidWorksConnectionError(RuntimeError):
    pass


def connect_solidworks(visible: bool = True):
    """Подключиться к запущенному SOLIDWORKS или запустить его через COM."""
    pythoncom.CoInitialize()
    try:
        try:
            app = win32com.client.GetActiveObject("SldWorks.Application")
        except Exception:
            app = win32com.client.Dispatch("SldWorks.Application")

        app.Visible = visible
        return app
    except Exception as exc:
        raise SolidWorksConnectionError(
            "Не удалось подключиться к SOLIDWORKS через COM. "
            "Проверьте установку, лицензию и разрядность Python."
        ) from exc



def get_new_part(app):
    """Создать новый документ Part через шаблон SOLIDWORKS."""

    template = app.GetUserPreferenceStringValue(8)

    if not template or template.startswith("~"):
        raise RuntimeError(
            "Не найден шаблон детали SOLIDWORKS. "
            "Проверьте настройки Default Templates."
        )

    model = app.NewDocument(template, 0, 0, 0)

    if model is None:
        raise RuntimeError(
            f"SOLIDWORKS не смог создать деталь "
            f"по шаблону: {template}"
        )

    return model

