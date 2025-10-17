import flet as ft
from datetime import datetime
import requests
import locale

locale.setlocale(locale.LC_ALL, 'es_VE')


class UI(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__(expand=True)
        self.page = page
        self.page.padding = 0
        self.page.theme_mode = ft.ThemeMode.DARK

        # ------ COLOR ------
        self.Color_Azul = "#1a44fd"

        # ------ Variable Importantes ------
        self.Session = False
        self.Data_User = {}
        self.dialog = ft.AlertDialog()
        self.domain1 = 'https://uenbjt.onrender.com'
        self.domain2 = 'http://127.0.0.1:8000'
        self.domain = self.domain2
        self.MESES_ES = [
            "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ]

        self.Button = ft.IconButton(
            icon=ft.Icons.LIGHT_MODE, on_click=self.ButtonTheme)

        # ------ Formulario -------
        self.User = ft.TextField(
            label='Usuario: ', prefix_icon=ft.Icons.PERSON, label_style=ft.TextStyle(color=ft.Colors.WHITE), text_style=ft.TextStyle(color=ft.Colors.WHITE))
        self.password = ft.TextField(
            label='Contraseña: ', prefix_icon=ft.Icons.PASSWORD, label_style=ft.TextStyle(color=ft.Colors.WHITE), text_style=ft.TextStyle(color=ft.Colors.WHITE))
        self.hoy = ft.TextField(label='hoy: ', prefix_icon=ft.Icons.TODAY,
                                label_style=ft.TextStyle(color=ft.Colors.WHITE))
        self.semana = ft.TextField(
            label='Semana: ', prefix_icon=ft.Icons.CALENDAR_VIEW_WEEK, label_style=ft.TextStyle(color=ft.Colors.WHITE))
        self.mes = ft.Dropdown(
            label='Mes: ', expand=True, prefix_icon=ft.Icons.CALENDAR_MONTH, col={'sm': 12, 'md': 6, 'lg': 4}, label_style=ft.TextStyle(color=ft.Colors.WHITE), options=[
                ft.DropdownOption(
                    key=1,
                    text='Enero',
                    content=ft.Text(
                        value='Enero',
                    ),
                ),
                ft.DropdownOption(
                    key=2,
                    text='Febrero',
                    content=ft.Text(
                        value='Febrero',
                    ),
                ),
                ft.DropdownOption(
                    key=3,
                    text='Marzo',
                    content=ft.Text(
                        value='Marzo',
                    ),
                ),
                ft.DropdownOption(
                    key=4,
                    text='Abril',
                    content=ft.Text(
                        value='Abril',
                    ),
                ),
                ft.DropdownOption(
                    key=5,
                    text='Mayo',
                    content=ft.Text(
                        value='Mayo',
                    ),
                ),
                ft.DropdownOption(
                    key=6,
                    text='Junio',
                    content=ft.Text(
                        value='Junio',
                    ),
                ),
                ft.DropdownOption(
                    key=7,
                    text='Julio',
                    content=ft.Text(
                        value='Julio',
                    ),
                ),
                ft.DropdownOption(
                    key=8,
                    text='Agosto',
                    content=ft.Text(
                        value='Agosto',
                    ),
                ),
                ft.DropdownOption(
                    key=9,
                    text='Septiembre',
                    content=ft.Text(
                        value='septiembre',
                    ),
                ),
                ft.DropdownOption(
                    key=10,
                    text='Ostubre',
                    content=ft.Text(
                        value='Ostubre',
                    ),
                ),
                ft.DropdownOption(
                    key=11,
                    text='Noviembre',
                    content=ft.Text(
                        value='Noviembre',
                    ),
                ),
                ft.DropdownOption(
                    key=12,
                    text='Diciembre',
                    content=ft.Text(
                        value='Diciembre',
                    ),
                ),
            ])
        self.periodo_mes = ft.Dropdown(
            label='Periodo: ', expand=True, col={'sm': 12, 'md': 12, 'lg': 4}, prefix_icon=ft.Icons.CALENDAR_VIEW_DAY_ROUNDED, label_style=ft.TextStyle(color=ft.Colors.WHITE))
        self.periodo = ft.Dropdown(
            label='Periodo: ', expand=True, col={'sm': 12, 'md': 12, 'lg': 7}, prefix_icon=ft.Icons.CALENDAR_VIEW_DAY_ROUNDED, label_style=ft.TextStyle(color=ft.Colors.WHITE))

        self.login = ft.Container(
            expand=True,
            padding=50,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=65,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            self.Button,
                        ]
                    ),
                    ft.Text('Login', font_family='vivaldi', size=40,
                            weight=ft.FontWeight('bold'), color=self.Color_Azul, text_align=ft.TextAlign.CENTER),
                    self.User,
                    self.password,
                    ft.Button('Login', width=200, icon=ft.Icons.LOGIN_ROUNDED,
                              height=50, on_click=self.Login)
                ]
            ),
        )
        if self.Session == False:
            self.page.controls.append(self.login)
            self.page.update()

    def Main(self):
        print(self.domain1+'/media/Usuario.jpg')
        self.home = ft.Container(
            alignment=ft.alignment.center,
            padding=35,
            expand=1,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=3,
                controls=[
                    ft.Text(f'Bienvenido: \n{self.Data_User['username']}', size=20,
                            text_align=ft.TextAlign.CENTER, weight=ft.FontWeight.BOLD),
                    ft.Image(
                        src=f'https://uenbjt.onrender.com/static/img/Usuario.jpg',
                        width=150,
                        height=150,
                        fit=ft.ImageFit.COVER,
                        border_radius=75,
                    ),
                ]
            )
        )

        main = ft.Container(
            expand=1,
            content=ft.Tabs(
                selected_index=0,
                tab_alignment=ft.TabAlignment.CENTER,
                unselected_label_color=ft.Colors.WHITE,
                label_color=ft.Colors.BLUE_300,
                tabs=[
                    ft.Tab('Home', content=self.home, ),
                    ft.Tab('Hoy', content=self.HoyContainer()),
                    ft.Tab('Mes', content=self.MesContainer()),
                    ft.Tab('Periodo', content=self.PeriodoContainer()),
                ],
            )
        )
        return main

    def Login(self, e):
        if len(self.User.value) and len(self.password.value):
            resultado = requests.post(
                f'{self.domain}/api/login/',
                json={
                    "username": f"{self.User.value}",
                    "password": f"{self.password.value}"
                }
            )
            data = resultado.json()
            if 'user' and 'Session' in data:
                self.Session = True
                self.Data_User = data['user']
                if self.Session:
                    self.page.clean()
                    # self.page.update()
                    self.page.add(self.Main())
            elif 'error' in data:
                self.dialog.title = ft.Text('Error')
                self.dialog.content = ft.Text(f'{resultado.json()['error']}')
                self.dialog.actions = [ft.TextButton(
                    'Aceptar', ft.Icons.CLOSE, self.Color_Azul, on_click=self.close_widget),]
                self.page.open(self.dialog)
            elif 'detail' in data:
                if data['detail'] == 'No User matches the given query.':
                    self.dialog.title = ft.Text('Error')
                    self.dialog.content = ft.Text('Usuario no Existe')
                    self.dialog.actions = [ft.TextButton(
                        'Aceptar', ft.Icons.CLOSE, self.Color_Azul, on_click=self.close_widget),]
                    self.page.open(self.dialog)

        else:
            self.dialog.title = ft.Text('Error de Validación¡')
            self.dialog.content = ft.Text('Los Campos no deben Estar Vacíos')
            self.dialog.actions = [ft.TextButton(
                'Aceptar', ft.Icons.CLOSE, self.Color_Azul, on_click=self.close_widget),]
            self.page.open(self.dialog)
            # self.page.update()

    def HoyContainer(self):
        # print(self.Data_User)
        resultado = requests.post(
            f'{self.domain}/api/asistencia/hoy/',
            json={
                "id": f"{self.Data_User['id']}",
                "is_staff": f"{self.Data_User['is_staff']}",
            }
        )

        if 'detail' in resultado.json():

            hoy = ft.Container(
                alignment=ft.alignment.center,
                padding=35,
                expand=1,
                content=ft.Column(
                    controls=[
                        ft.Text(f'{resultado.json()['detail']}', color=ft.Colors.WHITE),
                    ]
                )
            )
            return hoy
        elif isinstance(resultado.json(), list):
            for i in resultado.json():
                self.data_asis = i
                # print(i)
            fecha = self.data_asis['id_fecha']
            periodo = self.data_asis['id_periodo']
            icon = {}
            if self.data_asis['Asis']:
                icon['icon'] = ft.Icons.CHECK
                icon['color'] = ft.Colors.BLUE_800
            else:
                icon['icon'] = ft.Icons.CLOSE
                icon['color'] = ft.Colors.RED_700
            if self.data_asis['hora_salida']:
                hora_salida = datetime.strptime(
                    self.data_asis['hora_salida'], '%H:%M:%S').strftime('%I:%M %p')
            else:
                hora_salida = 'No registrada'
            if self.data_asis['hora_inicio'] and self.data_asis['Asis']:
                hora_inicio = datetime.strptime(
                    self.data_asis['hora_inicio'], '%H:%M:%S').strftime('%I:%M %p')
            else:
                hora_inicio = 'No registrada'

            hoy = ft.Container(
                alignment=ft.alignment.center,
                padding=35,
                expand=1,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    'Fecha: ', weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Text(
                                    f'{datetime.strptime(fecha['fecha'], '%Y-%m-%d').strftime('%A %d de %B de %Y').title()}', color=ft.Colors.WHITE),
                            ],
                        ),
                        ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text('Periodo: ',
                                        weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Text(f'{periodo['periodos']}', color=ft.Colors.WHITE),
                            ],
                        ),
                        ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text('¿Asistio?: ',
                                        weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Icon(icon['icon'], icon['color'],),
                            ],
                        ),
                        ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text('Hora de Entrada: ',
                                        weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Text(
                                    f'{hora_inicio}', color=ft.Colors.WHITE),
                            ],
                        ),
                        ft.Row(
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text('Hora de Salida: ',
                                        weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Text(
                                    f'{hora_salida}', color=ft.Colors.WHITE),
                            ],
                        ),
                    ],
                )
            )
            return hoy

    def MesContainer(self):
        try:
            resultado = requests.get(
                f'{self.domain}/api/asistencia/mes/',
                json={}
            )
        except Exception as e:
            print(e)
        self.periodo_mes.options = self.get_option_periodo(resultado.json())
        self.mostrar = ft.Column(expand=True, auto_scroll=True)
        mes = ft.Container(
            alignment=ft.alignment.center,
            padding=25,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.ResponsiveRow(
                        # expand=True,
                        # col={'sm':12, 'md':6, 'lg':3},
                        controls=[
                            self.periodo_mes,
                            self.mes,
                            ft.Button(
                                text='Consultar', expand=True, col={'sm': 12, 'md': 12, 'lg': 4}, icon=ft.Icons.QUERY_STATS, on_click=self.Mostrar_Mes)
                        ],
                    ),
                    ft.Row(controls=[self.mostrar], expand=True,
                           auto_scroll=True, scroll=ft.ScrollMode.AUTO)
                ],
            )
        )
        return mes

    def PeriodoContainer(self):
        try:
            resultado = requests.get(
                f'{self.domain}/api/asistencia/periodo/',
                json={}
            )
        except Exception as e:
            print(e)
        self.periodo.options = self.get_option_periodo(resultado.json())
        self.mostrar_periodo = ft.Column(expand=True, auto_scroll=True)
        periodo = ft.Container(
            alignment=ft.alignment.center,
            padding=25,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.ResponsiveRow(
                        controls=[
                            self.periodo,
                            ft.Button(
                                text='Consultar', col={'sm': 12, 'md': 6, 'lg': 5}, icon=ft.Icons.QUERY_BUILDER, on_click=self.Mostrar_Periodo),
                        ],
                    ),
                    ft.Row(controls=[self.mostrar_periodo], expand=True,
                           auto_scroll=True, scroll=ft.ScrollMode.AUTO)
                ],
            )
        )
        return periodo

    def get_option_periodo(self, periodos):
        options = []
        for periodo in periodos:
            options.append(
                ft.DropdownOption(
                    key=periodo['id'],
                    text=periodo['periodos'],
                    content=ft.Text(
                        value=periodo['periodos'],
                        color=ft.Colors.WHITE
                    ),
                )
            )
        return options

    def ButtonTheme(self, e):
        if self.page.theme_mode.value == 'dark':
            self.Button.icon = ft.Icons.DARK_MODE
            self.page.theme_mode = ft.ThemeMode.LIGHT
            self.page.update()
        elif self.page.theme_mode.value == 'light':
            self.Button.icon = ft.Icons.LIGHT_MODE
            self.page.theme_mode = ft.ThemeMode.DARK
            self.page.update()

    def Mostrar_Mes(self, e):
        if self.mes.value and self.periodo_mes:
            if self.mostrar.controls:
                self.mostrar.clean()
            resultado = requests.get(
                f'{self.domain}/api/asistencia/mes/',
                json={
                    "id_periodo": self.periodo_mes.value,
                    "mes": int(self.mes.value),
                    "id_user": self.Data_User['id']
                }
            )
            data = resultado.json()
            item = []
            item.append(ft.Text(
                f'Periodo: {data['periodo_actual']['periodos']} | Mes: {data['mes_actual']}', color=ft.Colors.WHITE))
            for semana, registro in data['asistencias_agrupadas'].items():
                item.append(
                    ft.Text(f'Semana: {semana}', color=ft.Colors.WHITE))
                rows = []
                for i in registro:
                    icon = {}
                    if i['Asis']:
                        icon['icon'] = ft.Icons.CHECK
                        icon['color'] = ft.Colors.BLUE_800
                        hora_entrada = datetime.strptime(
                            i['hora_inicio'], '%H:%M:%S').strftime('%I:%M %p').title()
                        if i['hora_salida']:
                            hora_salida = datetime.strptime(
                                i['hora_salida'], '%H:%M:%S').strftime('%I:%M %p').title()
                        else:
                            hora_salida = 'No registrada'
                    else:
                        icon['icon'] = ft.Icons.CLOSE
                        icon['color'] = ft.Colors.RED_700
                        hora_entrada = 'No registrada'
                        hora_salida = 'No registrada'

                    rows.append(ft.DataRow(cells=[
                        ft.DataCell(ft.Text(
                            f'{datetime.strptime(i['id_fecha']['fecha'], '%Y-%m-%d').strftime('%A %d de %B de %Y')}', color=ft.Colors.WHITE)),
                        ft.DataCell(
                            ft.Text(f'{i['id_User']['nombre']} {i['id_User']['apellido']}', color=ft.Colors.WHITE)),
                        ft.DataCell(
                            ft.Text(f'{hora_entrada}', color=ft.Colors.WHITE)),
                        ft.DataCell(ft.Text(f'{hora_salida}', color=ft.Colors.WHITE)),
                        ft.DataCell(
                            ft.Icon(name=icon['icon'], color=icon['color'])),
                    ]))
                item.append(ft.DataTable(
                    columns=[
                        ft.DataColumn(label=ft.Text(
                            'fecha', color=ft.Colors.WHITE)),
                        ft.DataColumn(label=ft.Text(
                            'usuario', color=ft.Colors.WHITE)),
                        ft.DataColumn(label=ft.Text(
                            'Hora de Entrada', color=ft.Colors.WHITE)),
                        ft.DataColumn(label=ft.Text(
                            'Hora de Salida', color=ft.Colors.WHITE)),
                        ft.DataColumn(label=ft.Text(
                            '¿Asistio?', color=ft.Colors.WHITE)),
                    ],
                    rows=rows,
                ))
            self.mostrar.controls = item
            self.mostrar.scroll = ft.ScrollMode.ALWAYS
            self.page.update()
        else:
            self.dialog.title = ft.Text('Error de Validación¡')
            self.dialog.content = ft.Text('Los Campos no deben Estar Vacíos')
            self.dialog.actions = [ft.TextButton(
                'Aceptar', ft.Icons.CLOSE, self.Color_Azul, on_click=self.close_widget),]
            self.page.open(self.dialog)

    def Mostrar_Periodo(self, e):
        if self.periodo.value:
            if self.mostrar_periodo.controls:
                self.mostrar_periodo.clean()
            resultado = requests.get(
                f'{self.domain}/api/asistencia/periodo/',
                json={
                    "id_periodo": self.periodo.value,
                    "id_user": self.Data_User['id']
                }
            )
            data = resultado.json()
            item = []
            item.append(ft.Text(
                f'Periodo: {data['periodo_actual']['periodos']}', color=ft.Colors.WHITE))
            for mes, semanas in data['asistencias_agrupadas'].items():
                item.append(
                    ft.Text(f'Mes: {self.MESES_ES[int(mes)]}', color=ft.Colors.WHITE))
                for semana, registro in semanas.items():
                    item.append(ft.Text(f'Semana: {semana}'))
                    rows = []
                    for i in registro:
                        icon = {}
                        if i['Asis']:
                            icon['icon'] = ft.Icons.CHECK
                            icon['color'] = ft.Colors.BLUE_800
                            hora_entrada = datetime.strptime(
                                i['hora_inicio'], '%H:%M:%S').strftime('%I:%M %p').title()
                            if i['hora_salida']:
                                hora_salida = datetime.strptime(
                                    i['hora_salida'], '%H:%M:%S').strftime('%I:%M %p').title()
                            else:
                                hora_salida = 'No registrada'
                        else:
                            icon['icon'] = ft.Icons.CLOSE
                            icon['color'] = ft.Colors.RED_700
                            hora_entrada = 'No registrada'
                            hora_salida = 'No registrada'
                        rows.append(ft.DataRow(cells=[
                            ft.DataCell(ft.Text(
                                f'{datetime.strptime(i['id_fecha']['fecha'], '%Y-%m-%d').strftime('%A %d de %B de %Y').title()}', color=ft.Colors.WHITE)),
                            ft.DataCell(
                                ft.Text(f'{i['id_User']['nombre']} {i['id_User']['apellido']}', color=ft.Colors.WHITE)),
                            ft.DataCell(
                                ft.Text(f'{hora_entrada}', color=ft.Colors.WHITE)),
                            ft.DataCell(
                                ft.Text(f'{hora_salida}', color=ft.Colors.WHITE)),
                            ft.DataCell(
                                ft.Icon(name=icon['icon'], color=icon['color'])),
                        ]))
                    item.append(ft.DataTable(
                        columns=[
                            ft.DataColumn(label=ft.Text(
                                'fecha', color=ft.Colors.WHITE)),
                            ft.DataColumn(label=ft.Text(
                                'usuario', color=ft.Colors.WHITE)),
                            ft.DataColumn(label=ft.Text(
                                'Hora de Entrada', color=ft.Colors.WHITE)),
                            ft.DataColumn(label=ft.Text(
                                'Hora de Salida', color=ft.Colors.WHITE)),
                            ft.DataColumn(label=ft.Text(
                                '¿Asistio?', color=ft.Colors.WHITE)),
                        ],
                        rows=rows,
                    ))
            self.mostrar_periodo.controls = item
            self.mostrar_periodo.scroll = ft.ScrollMode.ALWAYS
            self.page.update()
        else:
            self.dialog.title = ft.Text('Error de Validación¡')
            self.dialog.content = ft.Text('Los Campos no deben Estar Vacíos')
            self.dialog.actions = [ft.TextButton(
                'Aceptar', ft.Icons.CLOSE, self.Color_Azul, on_click=self.close_widget),]
            self.page.open(self.dialog)

    def close_widget(self, e):
        self.page.close(self.dialog)

    def Imagen_perfil(self):
        return self.Data_User['Image']


ft.app(target=lambda page: UI(page))
