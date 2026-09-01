from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton, )

from cute_tablet_bot.config import settings


snooze_minutes = settings.SNOOZE_MINS


main_menu_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="➕ Добавить таблетку"), KeyboardButton(text="Список таблеток")],
], resize_keyboard=True)

add_more_time_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="➕ Добавить ещё время", callback_data="add_more_time")],
    [InlineKeyboardButton(text="✅ Готово", callback_data="finish_times")],
])

def pill_confirmation(reminder_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="✅ Принял", callback_data=f"taken:{reminder_id}"),
        InlineKeyboardButton(text="❌ Пропустить приём", callback_data=f"skipped:{reminder_id}")
    ],
    [
        InlineKeyboardButton(
            text=f"⏳ Отложить на {snooze_minutes} минут",
            callback_data=f"snooze:{reminder_id}"
        )
    ]]
    )

def medicines_list_kb(medicines: list) -> InlineKeyboardMarkup:
    buttons = []

    for medicine in medicines:
        buttons.append([
            InlineKeyboardButton(
                text=f"{medicine["name"]} - {medicine["dosage"]}", callback_data=f"med:{medicine["id"]}")
        ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)

def medicines_actions_kb(med_id: int, is_active: bool, is_snooze_today: bool) -> InlineKeyboardMarkup:
    change_status_str = "❌ Отключить напоминания" if is_active else "Включить напоминания ✅"
    snooze_today_str = "🔔 Отменить 'Не беспокоить'" if is_snooze_today else "🔕 Не беспокоить сегодня"

    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✏️ Изменить напоминание", callback_data=f"edit_med:{med_id}")],

        [InlineKeyboardButton(text=change_status_str, callback_data=f"change_active_status:{med_id}")],

        [InlineKeyboardButton(text=snooze_today_str, callback_data=f"toggle_snooze_today:{med_id}")],

        [InlineKeyboardButton(text="Удалить таблетку", callback_data=f"delete:{med_id}"),
        InlineKeyboardButton(text="Назад к списку", callback_data=f"back_to_list")],
    ])


def delete_confirmation_kb(med_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅", callback_data=f"conf_delete:{med_id}"),
         InlineKeyboardButton(text="❌", callback_data=f"back_to_list")],
    ])


def change_menu_kb(med_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✏️ Название", callback_data=f"change:name:{med_id}"),],
        [InlineKeyboardButton(text="💊 Дозировку", callback_data=f"change:dosage:{med_id}")],
        [InlineKeyboardButton(text="⏰ Время приёма", callback_data=f"change:time:{med_id}")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data=f"med:{med_id}")],
    ])
