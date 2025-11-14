from maxapi.types import (
    LinkButton,
    CallbackButton,
    ButtonsPayload,
    MessageCreated,
    MessageCallback,
    Command
)

from maxapi import Router, F

router = Router()


def get_main_menu_buttons():
    return [
        [
            CallbackButton(
                text='📅 Посмотреть расписание',
                payload="schedule",
            )
        ],
        [
            LinkButton(
                text='🎓 Образовательная среда',
                url='https://lms.apu.fsin.gov.ru/login/index.php',
            )
        ],
        [
            LinkButton(
                text='🏛️ Официальный сайт Академии ФСИН России',
                url='https://apu.fsin.gov.ru/',
            )
        ]
    ]


@router.message_created(F.message.body.text.contains('главное меню'))
async def start2(event: MessageCreated):
    # await event.message.reply(
    #     text='Главное меню\n\nВыберите действие:',
    #     attachments=[
    #         ButtonsPayload(buttons=get_main_menu_buttons()).pack()
    #     ])
    await event.message.answer(
        text='Главное меню\n\nВыберите действие:',
        attachments=[
            ButtonsPayload(buttons=get_main_menu_buttons()).pack()
        ])


@router.message_created(Command('start'))
async def start(event: MessageCreated):
    await event.message.answer(
        text='Главное меню\n\nВыберите действие:',
        attachments=[
            ButtonsPayload(buttons=get_main_menu_buttons()).pack()
        ])
