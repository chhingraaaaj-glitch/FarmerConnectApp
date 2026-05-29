import json
import datetime
import webbrowser

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.core.text import LabelBase


# ================= FONT =================

try:
    LabelBase.register(
        name="Hindi",
        fn_regular="NotoSansDevanagari-Regular.ttf"
    )
    FONT_NAME = "Hindi"

except:
    FONT_NAME = "Roboto"


# ================= WINDOW =================

Window.clearcolor = (0.08, 0.08, 0.08, 1)


# ================= FILES =================

USER_FILE = "users.json"
POST_FILE = "posts.json"
CHAT_FILE = "chat.json"


class FarmerConnectApp(App):

    def build(self):

        self.users = self.load_json(USER_FILE)
        self.posts = self.load_json(POST_FILE)
        self.chats = self.load_json(CHAT_FILE)

        root = ScrollView()

        self.main = BoxLayout(
            orientation='vertical',
            padding=10,
            spacing=10,
            size_hint_y=None
        )

        self.main.bind(
            minimum_height=self.main.setter('height')
        )

        # ================= TITLE =================

        title = Label(
            text='🌾 किसान कनेक्ट सुपर ऐप',
            font_name=FONT_NAME,
            font_size='24sp',
            bold=True,
            color=(0, 1, 0, 1),
            size_hint_y=None,
            height=dp(60)
        )

        # ================= PROFILE =================

        profile_title = self.section_label(
            "👨‍🌾 किसान प्रोफाइल"
        )

        self.name_input = self.create_input(
            'किसान का नाम'
        )

        self.village_input = self.create_input(
            'गाँव का नाम'
        )

        self.phone_input = TextInput(
            hint_text='मोबाइल नंबर',
            multiline=False,
            input_filter='int',
            size_hint_y=None,
            height=dp(50)
        )

        save_btn = self.create_button(
            '✅ प्रोफाइल सेव करें',
            (0, 0.6, 0, 1),
            self.save_profile
        )

        # ================= POST =================

        post_title = self.section_label(
            "📢 खेती पोस्ट"
        )

        self.post_input = self.create_input(
            'खेती की समस्या लिखें'
        )

        add_post_btn = self.create_button(
            '📢 पोस्ट जोड़ें',
            (0.1, 0.3, 0.8, 1),
            self.add_post
        )

        # ================= MARKET =================

        market_title = self.section_label(
            "🛒 फसल मार्केट"
        )

        self.crop_input = self.create_input(
            'फसल का नाम'
        )

        self.quantity_input = self.create_input(
            'मात्रा'
        )

        self.price_input = TextInput(
            hint_text='कीमत',
            multiline=False,
            input_filter='float',
            size_hint_y=None,
            height=dp(50)
        )

        sell_btn = self.create_button(
            '🌾 फसल बेचें',
            (0.7, 0.35, 0, 1),
            self.sell_crop
        )

        # ================= LEARNING =================

        learning_title = self.section_label(
            "📚 खेती सीखें"
        )

        self.video_spinner = Spinner(
            text='वीडियो चुनें',
            values=(
                'जैविक खेती',
                'प्राकृतिक खाद',
                'ड्रिप सिंचाई',
                'फसल रोग समाधान',
                'ट्रैक्टर टिप्स'
            ),
            size_hint_y=None,
            height=dp(50)
        )

        learning_btn = self.create_button(
            '🎥 वीडियो खोलें',
            (0.4, 0, 0.6, 1),
            self.show_learning
        )

        # ================= WEATHER =================

        weather_btn = self.create_button(
            '🌦 मौसम जानकारी',
            (0, 0.5, 0.7, 1),
            self.open_weather
        )

        # ================= MANDI =================

        mandi_btn = self.create_button(
            '💵 मंडी भाव',
            (0.5, 0.1, 0, 1),
            self.open_mandi
        )

        # ================= CHAT =================

        chat_title = self.section_label(
            "💬 कम्युनिटी चैट"
        )

        self.chat_input = self.create_input(
            'संदेश लिखें'
        )

        chat_btn = self.create_button(
            '📨 संदेश भेजें',
            (0.7, 0, 0, 1),
            self.send_chat
        )

        # ================= FEED =================

        self.feed_layout = GridLayout(
            cols=1,
            spacing=dp(10),
            padding=dp(10),
            size_hint_y=None
        )

        self.feed_layout.bind(
            minimum_height=self.feed_layout.setter('height')
        )

        feed_scroll = ScrollView(
            size_hint_y=None,
            height=dp(500)
        )

        feed_scroll.add_widget(self.feed_layout)

        widgets = [

            title,

            profile_title,
            self.name_input,
            self.village_input,
            self.phone_input,
            save_btn,

            post_title,
            self.post_input,
            add_post_btn,

            market_title,
            self.crop_input,
            self.quantity_input,
            self.price_input,
            sell_btn,

            learning_title,
            self.video_spinner,
            learning_btn,

            weather_btn,
            mandi_btn,

            chat_title,
            self.chat_input,
            chat_btn,

            feed_scroll
        ]

        for widget in widgets:
            self.main.add_widget(widget)

        root.add_widget(self.main)

        self.load_feed()

        return root

    # ================= COMMON UI =================

    def section_label(self, text):

        return Label(
            text=text,
            font_name=FONT_NAME,
            font_size='20sp',
            bold=True,
            color=(1, 1, 0, 1),
            size_hint_y=None,
            height=dp(40)
        )

    def create_input(self, hint):

        return TextInput(
            hint_text=hint,
            multiline=False,
            size_hint_y=None,
            height=dp(50)
        )

    def create_button(self, text, color, func):

        btn = Button(
            text=text,
            size_hint_y=None,
            height=dp(50),
            background_color=color
        )

        btn.bind(on_press=func)

        return btn

    # ================= POPUP =================

    def popup_message(self, message):

        popup = Popup(
            title='जानकारी',
            content=Label(
                text=message,
                font_name=FONT_NAME
            ),
            size_hint=(0.7, 0.3)
        )

        popup.open()

    # ================= VALIDATION =================

    def profile_ready(self):

        if not self.name_input.text.strip():

            self.popup_message(
                "⚠ पहले प्रोफाइल भरें"
            )

            return False

        return True

    # ================= SAVE PROFILE =================

    def save_profile(self, instance):

        name = self.name_input.text.strip()
        village = self.village_input.text.strip()
        phone = self.phone_input.text.strip()

        if not name:
            self.popup_message("⚠ नाम लिखें")
            return

        if len(phone) != 10:
            self.popup_message("⚠ सही मोबाइल नंबर लिखें")
            return

        profile = {
            "name": name,
            "village": village,
            "phone": phone
        }

        self.users.append(profile)

        self.save_json(USER_FILE, self.users)

        self.popup_message(
            "✅ प्रोफाइल सेव हो गई"
        )

    # ================= POST =================

    def add_post(self, instance):

        if not self.profile_ready():
            return

        message = self.post_input.text.strip()

        if not message:
            self.popup_message("⚠ कुछ लिखें")
            return

        post = {
            "type": "post",
            "name": self.name_input.text,
            "village": self.village_input.text,
            "message": message,
            "time": datetime.datetime.now().strftime(
                "%d-%m-%Y %I:%M %p"
            )
        }

        self.posts.append(post)

        self.save_json(POST_FILE, self.posts)

        self.show_post(post)

        self.post_input.text = ""

    # ================= SELL =================

    def sell_crop(self, instance):

        if not self.profile_ready():
            return

        crop = self.crop_input.text.strip()

        if not crop:
            self.popup_message(
                "⚠ फसल का नाम लिखें"
            )
            return

        crop_data = {
            "type": "crop",
            "name": self.name_input.text,
            "crop": crop,
            "quantity": self.quantity_input.text,
            "price": self.price_input.text,
            "time": datetime.datetime.now().strftime(
                "%d-%m-%Y %I:%M %p"
            )
        }

        self.posts.append(crop_data)

        self.save_json(POST_FILE, self.posts)

        self.show_crop(crop_data)

        self.crop_input.text = ""
        self.quantity_input.text = ""
        self.price_input.text = ""

    # ================= CHAT =================

    def send_chat(self, instance):

        if not self.profile_ready():
            return

        message = self.chat_input.text.strip()

        if not message:
            self.popup_message(
                "⚠ संदेश लिखें"
            )
            return

        chat = {
            "name": self.name_input.text,
            "message": message,
            "time": datetime.datetime.now().strftime(
                "%d-%m-%Y %I:%M %p"
            )
        }

        self.chats.append(chat)

        self.save_json(CHAT_FILE, self.chats)

        self.show_chat(chat)

        self.chat_input.text = ""

    # ================= FEED LABEL =================

    def create_feed_label(self, text):

        label = Label(
            text=text,
            markup=True,
            font_name=FONT_NAME,
            size_hint_y=None,
            text_size=(Window.width - 80, None),
            halign='left',
            valign='top'
        )

        label.bind(
            texture_size=lambda instance, value:
            setattr(instance, 'height', value[1] + 40)
        )

        return label

    # ================= SHOW POST =================

    def show_post(self, item):

        text = f'''
[b]👨‍🌾 किसान:[/b] {item["name"]}

🏡 गाँव: {item["village"]}

📢 {item["message"]}

🕒 {item["time"]}
'''

        self.feed_layout.add_widget(
            self.create_feed_label(text),
            index=0
        )

    # ================= SHOW CROP =================

    def show_crop(self, item):

        text = f'''
[b]🌾 फसल मार्केट[/b]

👨‍🌾 किसान: {item["name"]}

🌱 फसल: {item["crop"]}

⚖ मात्रा: {item["quantity"]}

💰 कीमत: ₹{item["price"]}

🕒 {item["time"]}
'''

        self.feed_layout.add_widget(
            self.create_feed_label(text),
            index=0
        )

    # ================= SHOW CHAT =================

    def show_chat(self, item):

        text = f'''
[b]💬 कम्युनिटी चैट[/b]

👨‍🌾 {item["name"]}

🗨 {item["message"]}

🕒 {item["time"]}
'''

        self.feed_layout.add_widget(
            self.create_feed_label(text),
            index=0
        )

    # ================= LEARNING =================

    def show_learning(self, instance):

        topic = self.video_spinner.text

        links = {

            "जैविक खेती":
            "https://www.youtube.com/results?search_query=जैविक+खेती",

            "प्राकृतिक खाद":
            "https://www.youtube.com/results?search_query=प्राकृतिक+खाद",

            "ड्रिप सिंचाई":
            "https://www.youtube.com/results?search_query=drip+irrigation+hindi",

            "फसल रोग समाधान":
            "https://www.youtube.com/results?search_query=plant+disease+solution+hindi",

            "ट्रैक्टर टिप्स":
            "https://www.youtube.com/results?search_query=tractor+tips+hindi"
        }

        webbrowser.open(
            links.get(topic)
        )

    # ================= WEATHER =================

    def open_weather(self, instance):

        webbrowser.open(
            "https://www.google.com/search?q=आज+का+मौसम"
        )

    # ================= MANDI =================

    def open_mandi(self, instance):

        webbrowser.open(
            "https://agmarknet.gov.in/"
        )

    # ================= SAVE JSON =================

    def save_json(self, filename, data):

        with open(
            filename,
            'w',
            encoding='utf-8'
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    # ================= LOAD JSON =================

    def load_json(self, filename):

        try:

            with open(
                filename,
                'r',
                encoding='utf-8'
            ) as file:

                return json.load(file)

        except:

            return []

    # ================= LOAD FEED =================

    def load_feed(self):

        for item in self.posts:

            if item.get("type") == "post":
                self.show_post(item)

            elif item.get("type") == "crop":
                self.show_crop(item)

        for chat in self.chats:
            self.show_chat(chat)


FarmerConnectApp().run()