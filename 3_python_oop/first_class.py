class MyName:
    """Опис класу / Документація"""
    total_names = 0  # Class Variable

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        """Ініціалізація класу з перевіркою імені та форматуванням"""
        if name is None:
            raw_name = self.anonymous_user().name
        else:
            raw_name = str(name).strip()
            # Перевірка: чи ім'я містить лише літери
            if not raw_name.isalpha():
                raise ValueError("Ім'я може містити лише літери!")

        # Завжди починається з великої літери
        self.name = raw_name.capitalize()
        self.domain = domain.lstrip("@")
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає рядок з ім'ям"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає email"""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає результат у форматі: User #<id>: <name> (<email>)"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str | None = None) -> str:
        """Instance method — дозволяє змінити частину після @"""
        active_domain = (domain if domain is not None else self.domain).lstrip("@")
        return f"{self.name}@{active_domain}"

    def name_length(self) -> int:
        """Рахує кількість букв у імені"""
        return len(self.name)

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає рядок із записом у файл"""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{self.full_name}, letters: {self.name_length()}\n")

    @classmethod
    def anonymous_user(cls):
        """Class method"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message: str = "Hello to everyone!") -> str:
        """Static method"""
        return f"You say: {message}"


print("Розпочинаємо створювати об'єкти!")
# Додано власне ім'я ("yurii" навмисно з малої літери для перевірки .capitalize())
names = ("Bohdan", "Marta", None, "yurii")
all_names = {}

for item in names:
    try:
        obj = MyName(item)
        all_names[str(item)] = obj
    except ValueError as err:
        print(f"Помилка для '{item}': {err}")

for key, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is full_name property: {me.full_name}
This is name length: {me.name_length()}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} custom domain call: {me.create_email("gmail.com")}
This is static {type(MyName.say_hello)} custom greeting: {me.say_hello("Привіт усім! Це змінене привітання.")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")
    me.save_to_file("users.txt")

print(f"Кількість елементів у кортежі names: {len(names)}")
print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")