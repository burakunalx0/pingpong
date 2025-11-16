# main.py

from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ReferenceListProperty, ObjectProperty
from kivy.vector import Vector
from kivy.clock import Clock
from random import randint


# --------------------
# 1. Raket Sınıfı
# --------------------
class PongPaddle(Widget):
    score = NumericProperty(0)

    def bounce_ball(self, ball):
        """Top rakete çarptığında hızı tersine çevirir ve yönü ayarlar."""
        if self.collide_widget(ball):
            vx, vy = ball.velocity

            # Raketin merkezinden ne kadar uzakta çarpıldığını hesapla
            offset = (ball.center_y - self.center_y) / (self.height / 2)

            # Hızı tersine çevir, yönü ayarla ve hızı biraz artır
            bounced = Vector(-1 * vx, vy)
            vel = bounced * 1.1

            # Yeni hızı ayarla
            ball.velocity = vel.x, vel.y + offset


# --------------------
# 2. Top Sınıfı
# --------------------
class PongBall(Widget):
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x, velocity_y)

    def move(self):
        """ Topun konumunu hız vektörüne göre günceller. """
        self.pos = Vector(*self.velocity) + self.pos


# --------------------
# 3. Oyun Mantığı Sınıfı
# --------------------
class PongGame(Widget):
    # KV dosyasından gelen nesneleri bağlamak için kullanılır
    ball = ObjectProperty(None)
    player1 = ObjectProperty(None)
    player2 = ObjectProperty(None)

    def serve_ball(self, vel=(4, 0)):
        """ Oyunu başlatmak için topu merkeze koyar ve rastgele bir yöne fırlatır. """
        self.ball.center = self.center
        # Y ekseninde rastgele bir hız (dikey hareket) verilir
        self.ball.velocity = vel[0], randint(-8, 8)

    def update(self, dt):
        """ Oyunun sürekli çalıştığı ana döngü (60 FPS). """
        self.ball.move()

        # Raket çarpışmaları
        self.player1.bounce_ball(self.ball)
        self.player2.bounce_ball(self.ball)

        # Üst ve Alt kenar çarpışmaları (Yönü tersine çevir)
        if (self.ball.y < 0) or (self.ball.top > self.height):
            self.ball.velocity_y *= -1

            # Gol Kontrolü (Sağ/Sol kenar çarpışmaları)
        if self.ball.x < self.x:  # Oyuncu 2 gol attı
            self.player2.score += 1
            self.serve_ball(vel=(4, 0))  # Topu tekrar ortaya at

        if self.ball.right > self.width:  # Oyuncu 1 gol attı
            self.player1.score += 1
            self.serve_ball(vel=(-4, 0))  # Topu tekrar ortaya at

    def on_touch_move(self, touch):
        """ Fare/dokunmatik hareketini yakalar ve raketleri hareket ettirir. """

        # Sol raket kontrolü (Ekranın sol 1/3'ü)
        if touch.x < self.width / 3:
            self.player1.center_y = touch.y

        # Sağ raket kontrolü (Ekranın sağ 1/3'ü)
        if touch.x > self.width - self.width / 3:
            self.player2.center_y = touch.y


# --------------------
# 4. Uygulama Sınıfı ve Başlatma
# --------------------
class PongApp(App):
    def build(self):
        game = PongGame()
        game.serve_ball()
        # update metodunu saniyede 60 kez (1.0/60.0) çağırarak oyun döngüsünü başlat
        Clock.schedule_interval(game.update, 1.0 / 60.0)
        return game


if __name__ == '__main__':
    PongApp().run()