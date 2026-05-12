# Трек A: Абстрактная фабрика для переключения провайдеров интеграции

Проект реализует систему отправки уведомлений студенту с возможностью переключения между провайдерами мессенджера. Используется паттерн "Абстрактная фабрика" для создания согласованных семейств компонентов.

## Структура проекта

```
prakt-3/
├── config/
│   └── config.yaml           # Конфигурация выбора провайдера
├── src/
│   ├── __init__.py
│   ├── contracts/            # Абстрактные контракты
│   │   ├── __init__.py
│   │   ├── messenger_client.py
│   │   ├── authentication.py
│   │   ├── serializer.py
│   │   └── error_handler.py
│   ├── providers/
│   │   ├── __init__.py
│   │   ├── provider_a/       # Семейство компонентов ПровайдераА
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── auth.py
│   │   │   ├── serializer.py
│   │   │   └── error_handler.py
│   │   ├── provider_b/       # Семейство компонентов ПровайдераБ
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── auth.py
│   │   │   ├── serializer.py
│   │   │   └── error_handler.py
│   │   └── factory.py        # Абстрактная фабрика
│   ├── notification.py       # Компонент отправки уведомлений
│   └── config_loader.py      # Загрузка конфигурации
├── tests/
│   ├── __init__.py
│   ├── test_provider_a_factory.py
│   ├── test_provider_b_factory.py
│   ├── test_notification_provider_a.py
│   ├── test_notification_provider_b.py
│   └── conftest.py
├── README.md
├── requirements.txt
├── diagram.puml               # UML диаграмма
└── РЕШЕНИЕ.md                 # Краткая записка об анализе
```

## Установка и запуск

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск тестов

```bash
pytest tests/ -v
```

## Конфигурация

В файле `config/config.yaml` указывается выбор провайдера:

```yaml
provider: provider_a  # или provider_b
```

Доменная логика не знает о выборе провайдера — он управляется на границе приложения.

## Ключевые компоненты

### Абстрактные контракты (src/contracts/)

- **MessengerClient**: отправка сообщений
- **Authentication**: аутентификация в сервисе провайдера
- **MessageSerializer**: сериализация сообщения для отправки
- **ErrorHandler**: обработка ошибок специфичные для провайдера

### Конкретные реализации

- **ПровайдерА**: своя реализация всех четырёх компонентов
- **ПровайдерБ**: своя реализация всех четырёх компонентов

### Абстрактная фабрика (src/providers/factory.py)

Создаёт согласованное семейство компонентов для выбранного провайдера. Гарантирует, что не смешиваются компоненты разных провайдеров.

### Компонент отправки уведомлений (src/notification.py)

Использует компоненты фабрики для отправки уведомления. Не зависит от конкретного провайдера.

## Тестирование

**4 основных теста:**

1. `test_provider_a_factory.py::test_create_provider_a_family()` — корректность создания семейства ПровайдераА
2. `test_provider_b_factory.py::test_create_provider_b_family()` — корректность создания семейства ПровайдераБ
3. `test_notification_provider_a.py::test_send_notification_uses_provider_a_components()` — отправка уведомления с компонентами ПровайдераА
4. `test_notification_provider_b.py::test_send_notification_uses_provider_b_components()` — отправка уведомления с компонентами ПровайдераБ

Все тесты изолированы, используются mock-объекты, реальная сеть не задействована.

## Уточнение изменчивости и выбора паттерна

См. файл `РЕШЕНИЕ.md`
