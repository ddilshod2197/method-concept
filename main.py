class Arxitektor:
    def __init__(self, ism, tajriba):
        self.ism = ism
        self.tajriba = tajriba

    def metod(self):
        print(f"Men {self.ism} ismli arxitektorman. Men {self.tajriba} yillik tajribaga egaaman.")

arxitektor = Arxitektor("Dasturchi", "10 yil")
arxitektor.metod()
```

```python
class Arxitektor:
    def __init__(self, ism, tajriba):
        self.ism = ism
        self.tajriba = tajriba

    def metod(self):
        print(f"Men {self.ism} ismli arxitektorman. Men {self.tajriba} yillik tajribaga egaaman.")

class GoogleArxitektor(Arxitektor):
    def __init__(self, ism, tajriba):
        super().__init__(ism, tajriba)

    def metod(self):
        print(f"Men {self.ism} ismli Google arxitektorman. Men {self.tajriba} yillik tajribaga egaaman.")

class MetaArxitektor(Arxitektor):
    def __init__(self, ism, tajriba):
        super().__init__(ism, tajriba)

    def metod(self):
        print(f"Men {self.ism} ismli Meta arxitektorman. Men {self.tajriba} yillik tajribaga egaaman.")

google_arxitektor = GoogleArxitektor("Dasturchi", "10 yil")
google_arxitektor.metod()

meta_arxitektor = MetaArxitektor("Dasturchi", "10 yil")
meta_arxitektor.metod()
