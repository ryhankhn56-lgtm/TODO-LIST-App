import streamlit as st

st.title("📝 To-Do List App")

# Initialize tasks list
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ---- Add new task ----
new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip() != "":
        st.session_state.tasks.append(
            {"task": new_task, "done": False}
        )
        st.success("Task added successfully!")
    else:
        st.error("Please enter a valid task.")

st.divider()

# ---- Display tasks ----
st.subheader("Your Tasks")

if len(st.session_state.tasks) == 0:
    st.info("No tasks added yet.")
else:
    for i, task in enumerate(st.session_state.tasks):
        col1, col2, col3 = st.columns([6, 2, 2])

        # Checkbox to mark task as done
        with col1:
            completed = st.checkbox(
                task["task"],
                value=task["done"],
                key=f"task_{i}"
            )
            task["done"] = completed

        # Status column
        with col2:
            st.write("✅ Done" if task["done"] else "⏳ Pending")

        # Delete task
        with col3:
            if st.button("🗑️ Delete", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                