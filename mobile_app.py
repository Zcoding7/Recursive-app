import flet as ft

def tail_sum_trace(n: int, acc: int = 0, steps: list = None):
    if steps is None:
        steps = []
    steps.append(f"tail_sum(n={n}, acc={acc})")
    if n == 0:
        return acc, steps
    return tail_sum_trace(n - 1, acc + n, steps)

def tailrec_list(n: int, num: int, out: list = None):
    if out is None:
        out = []
    if n > num:
        return out
    out.append(n)
    return tailrec_list(n + 1, num, out)

def incdec_list(n: int, num: int, out: list = None):
    if out is None:
        out = []
    if n < 1 or n > num:
        return out
    out.append(n)
    incdec_list(n - 1, num, out)
    out.append(n)
    return out

def main(page: ft.Page):
    page.title = "Recursion Patterns Studio"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 16
    page.scroll = ft.ScrollMode.AUTO

    n_sum_input = ft.TextField(label="Enter n (try 3 or 6)", value="6", keyboard_type=ft.KeyboardType.NUMBER)
    guess_input = ft.TextField(label="Your guess (optional)", keyboard_type=ft.KeyboardType.NUMBER)
    sum_result = ft.Text("tail_sum(4) = 10 | tail_sum(5) = 15", selectable=True, color=ft.Colors.CYAN_200)

    def run_tail_sum(e):
        try:
            n = int(n_sum_input.value.strip())
            if n < 0 or n > 500:
                sum_result.value = "Enter a number between 0 and 500."
            else:
                res, trace = tail_sum_trace(n)
                g = guess_input.value.strip()
                guess_msg = f"\nYour guess: {g} ({'Correct!' if g == str(res) else 'Actual: ' + str(res)})" if g else ""
                sum_result.value = f"tail_sum({n}) = {res}{guess_msg}\n\nCall Stack:\n" + "\n".join(trace)
        except ValueError:
            sum_result.value = "Please enter a valid integer."
        page.update()

    n_up_input = ft.TextField(label="Enter n to print 1 to n", value="5", keyboard_type=ft.KeyboardType.NUMBER)
    up_result = ft.Text("Sequence will appear here...", selectable=True, color=ft.Colors.GREEN_200)

    def run_tailrec(e):
        try:
            n = int(n_up_input.value.strip())
            if n < 1 or n > 500:
                up_result.value = "Enter a number between 1 and 500."
            else:
                seq = tailrec_list(1, n)
                up_result.value = " → ".join(map(str, seq))
        except ValueError:
            up_result.value = "Please enter a valid integer."
        page.update()

    n_incdec_input = ft.TextField(label="Enter any number n", value="4", keyboard_type=ft.KeyboardType.NUMBER)
    incdec_result = ft.Text("Sequence will appear here...", selectable=True, color=ft.Colors.AMBER_200)

    def run_incdec(e):
        try:
            n = int(n_incdec_input.value.strip())
            if n < 1 or n > 250:
                incdec_result.value = "Enter a number between 1 and 250."
            else:
                seq = incdec_list(n, n)
                incdec_result.value = " → ".join(map(str, seq))
        except ValueError:
            incdec_result.value = "Please enter a valid integer."
        page.update()

    tab1 = ft.Column([
        n_sum_input,
        guess_input,
        ft.FilledButton("Run tail_sum()", on_click=run_tail_sum),
        ft.Container(sum_result, padding=12, bgcolor=ft.Colors.SURFACE_VARIANT, border_radius=8)
    ], spacing=12)

    tab2 = ft.Column([
        n_up_input,
        ft.FilledButton("Run tailrec(1, n)", on_click=run_tailrec),
        ft.Container(up_result, padding=12, bgcolor=ft.Colors.SURFACE_VARIANT, border_radius=8)
    ], spacing=12)

    tab3 = ft.Column([
        n_incdec_input,
        ft.FilledButton("Run incdec(n, n)", on_click=run_incdec),
        ft.Container(incdec_result, padding=12, bgcolor=ft.Colors.SURFACE_VARIANT, border_radius=8)
    ], spacing=12)

    tabs = ft.Tabs(
        selected_index=0,
        tabs=[
            ft.Tab(text="Tail Sum", content=ft.Container(tab1, padding=ft.padding.only(top=15))),
            ft.Tab(text="1 to n", content=ft.Container(tab2, padding=ft.padding.only(top=15))),
            ft.Tab(text="Inc / Dec", content=ft.Container(tab3, padding=ft.padding.only(top=15)))
        ],
        expand=True
    )

    page.add(
        ft.Text("🔁 Recursion Patterns Studio", size=22, weight=ft.FontWeight.BOLD),
        tabs
    )

ft.app(target=main)
