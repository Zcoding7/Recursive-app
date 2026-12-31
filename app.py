import streamlit as st

st.set_page_config(page_title="Recursion Patterns Studio", page_icon="🔁", layout="centered")
st.title("🔁 Recursion Patterns Studio")
st.caption("Explore Tail Recursion with Accumulators, Count-Up Recursion, and Decreasing-Increasing Recursion.")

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

tab1, tab2, tab3 = st.tabs([
    "➕ Tail Sum (Accumulator)",
    "⬆️ Count Up (1 to n)",
    "↕️ Decreasing & Increasing"
])

with tab1:
    st.subheader("Tail Recursion with Accumulator")
    st.info("In tail recursion, the recursive call is the very last action, passing the running total forward via `acc`.")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("tail_sum(4)", f"{tail_sum_trace(4)[0]}", "4 + 3 + 2 + 1")
    with col2:
        st.metric("tail_sum(5)", f"{tail_sum_trace(5)[0]}", "5 + 4 + 3 + 2 + 1")

    st.divider()

    n_sum = st.number_input("Enter a number (try 3 or 6):", min_value=0, max_value=500, value=6, step=1)
    user_guess = st.text_input("Predict the result before running (optional):", placeholder="e.g., 21")

    if st.button("Run tail_sum()", type="primary", use_container_width=True):
        result, trace = tail_sum_trace(int(n_sum))
        st.success(f"**tail_sum({n_sum}) = {result}**")
        if user_guess.strip():
            if user_guess.strip() == str(result):
                st.balloons()
                st.write(f"🎉 Spot on! Your guess (`{user_guess}`) matches the answer.")
            else:
                st.warning(f"Your guess was `{user_guess}`, and the actual result is `{result}`.")

        st.markdown("**Call Stack Trace:**")
        st.code("\n".join(trace), language="python")

with tab2:
    st.subheader("Tail Recursion: Print 1 to n")
    n_up = st.number_input("Enter n to print 1 to n:", min_value=1, max_value=500, value=5, step=1)

    if st.button("Run tailrec(1, n)", type="primary", use_container_width=True):
        sequence = tailrec_list(1, int(n_up))
        st.success(" → ".join(map(str, sequence)))
        st.code("\n".join(map(str, sequence)), language="text")

with tab3:
    st.subheader("Head & Tail Recursion: Decreasing then Increasing")
    st.caption("Prints `n` before the recursive call (going down) and again after the call returns (coming back up).")
    n_incdec = st.number_input("Enter any number n:", min_value=1, max_value=250, value=4, step=1)

    if st.button("Run incdec(n, n)", type="primary", use_container_width=True):
        sequence = incdec_list(int(n_incdec), int(n_incdec))
        st.success(" → ".join(map(str, sequence)))
        st.code("\n".join(map(str, sequence)), language="text")
