import io
import aboutyou

class DummyThread:
    def __init__(self, target, args=()):
        self._target = target
        self._args = args

    def start(self):
        # Run target synchronously to make output deterministic
        self._target(*self._args)

    def join(self):
        pass

def test_sing_song_outputs_all_lyrics_in_order(monkeypatch):
    # Replace Thread so threads run sequentially and patch sleep to avoid delays
    monkeypatch.setattr(aboutyou, "Thread", DummyThread)
    monkeypatch.setattr(aboutyou.time, "sleep", lambda *a, **k: None)

    buf = io.StringIO()
    monkeypatch.setattr(aboutyou.sys, "stdout", buf)

    aboutyou.sing_song()

    output = buf.getvalue()
    expected = (
        "Do you think I have forgotten?\n"
        "Do you think I have forgotten?\n"
        "Do you think I have forgotten\n"
        "https://link.dana.id/danakaget?c=sqyxvvz6e&r=by7I5j&orderId=20251128101214837115010300166877351396737"
        "about you?\n"
        "There was something bout you that now I cant remember\n"
        "Its the same damn thing that made my heart surrender\n"
        "https://app.shopeepay.co.id/u/tYPW6ZmFuDJif1r6cVTiW"
        "And I miss you on a train, I miss you in the morning\n"
        "I never know what to think about\n"
        "https://link.dana.id/danakaget?c=sqbszam8j&r=by7I5j&orderId=20251128101214855515010300166877351444301"
        "I think about youuuuuuuuuuuuuuuuuuuuuuuuuuu\n"
    )

    assert output == expected