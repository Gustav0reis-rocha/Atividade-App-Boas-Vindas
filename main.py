from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class MeuApp(App):
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            spacing = 10,
            padding = 20
        )
        
        self.titulo = Label(
            text="App de Boas-Vindas",
            font_size=24,
            color = (0.2, 0.1, 0.9, 1)
        )
        layout.add_widget(self.titulo)
        
        self.text_input = TextInput(hint_text="Digite seu nome")
        layout.add_widget(self.text_input)
        
        self.botao = Button(
            text="Enviar",
            on_press=self.mostrar_mensagem,
            background_color = (0.3, 0.1, 0.9, 1),                       
            color=(1, 1, 1, 1),
            font_size=20, 
            size_hint=(1, 0.2)
        )
        layout.add_widget(self.botao)
        
        self.mensagem = Label(text="")
        layout.add_widget(self.mensagem)
        
        return layout
    
    def mostrar_mensagem(self, instance):
        nome = self.text_input.text
        if nome:
            self.mensagem.text = f"Bem-vindo(a), {nome}!"
        else:
            self.mensagem.text = "Por favor, digite seu nome."

if __name__ == '__main__':
    MeuApp().run()
