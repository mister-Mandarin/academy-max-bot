from maxapi.types import (
    LinkButton,
    CallbackButton,
    ButtonsPayload,
)

from maxapi.types import (
    MessageCreated,
    MessageCallback,
    MessageButton,
    Command
)

from maxapi import Router

router = Router()


@router.message_callback('schedule')
async def schedule_message_callback(callback: MessageCallback):
    schedule_buttons = [
        [
            LinkButton(
                text='Расписание для студентов',
                url="https://apu.fsin.gov.ru/reestr/student/",
            )
        ],
        [
            LinkButton(
                text='Расписание для курсантов',
                url='https://apu.fsin.gov.ru/reestr/cadet/',
            )
        ],
        [
            MessageButton(
                text='🔙 В главное меню',
            )
        ]
    ]

    await callback.message.edit(
        text='Выберите необходимое расписание: ',
        attachments=[
            ButtonsPayload(buttons=schedule_buttons).pack()
        ])




# @router.message_callback()
# async def message_callback(callback: MessageCallback):
#     await callback.message.answer('Вы нажали на Callback!')
