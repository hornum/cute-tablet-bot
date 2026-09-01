HELP_COMMAND_TEXT = ("/start - Главное меню\n"
                     "/help - Показать команды\n"
                     "/add - Добавить таблетку\n"
                     "/list - Список всех таблеток\n")

def get_start_command_text(f_name: str, help_text: str) -> str:
    return (f"Привет, {f_name}!\n\n"
        f"Этот бот будет присылать тебе напоминания о приёме таблеток.\n\n"
        f"Чтобы начать, добавь хотя бы одну таблетку командой /add или через кнопки меню.\n\n"
        f"❗️❗️ ВАЖНО: "
        f"Сейчас в боте отсутствует выбор часового пояса, поэтому все напоминания работают по МОСКОВСКОМУ ВРЕМЕНИ\n\n"
        f"Основные команды:\n\n{help_text}")

def get_medicine_card_text(
        name: str,
        dosage: str,
        times: str,
        status: str,
        snooze: str,
) -> str:
    return(
        f"Что хотите сделать?\n\n"
        f"Название: {name}\n"
        f"Дозировка: {dosage}\n"
        f"Время приёма: {times}\n"
        f"Статус напоминаний: {status}"
        f"{snooze}"
    )
