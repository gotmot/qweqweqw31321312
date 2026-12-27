if "minutes" in request.GET:
    raw = request.GET.get("minutes", "").strip()
    if raw:
        try:
            minutes = int(raw)
        except ValueError:
            context["error"] = "Введите целое число"
        else:
            if minutes < 0:
                context["error"] = "Количество минут не может быть отрицательным"
            else:
                context["hours"] = minutes // 60
                context["minutes_left"] = minutes % 60
