import streamlit as st
import subprocess
import os
import streamlit.components.v1 as components
import paramiko

st.set_page_config(page_title="Cloud-ControlX", page_icon="🚀")

st.sidebar.title("🚀 DevOps Control Dashboard")
section = st.sidebar.selectbox("Go to Section", [
    "🏠 Home",
    "⚙️ Core Tools",
    "🐍 Python Projects",
    "☁️ AWS Projects",
    "📸 JavaScript Projects"
])

# ---------------------------- Home ----------------------------
if section == "🏠 Home":
    st.title("🚀 Welcome to Cloud-ControlX Dashboard")
    st.markdown("""
    ### 🌐 Unified DevOps + Cloud + AI Control Panel
    This dashboard integrates your complete set of tools:
    - ⚙️ Python Utilities
    - ☁️ AWS Automation
    - 📸 JavaScript Media Apps
    - 💻 Linux & SSH Tools
    - 🤖 AI Tools (Gradio Gemini)
    """)

# ---------------------------- Core Tools ----------------------------
elif section == "⚙️ Core Tools":
    st.header("⚙️ Core DevOps & Utility Tools")
    core = st.radio("Select Tool", [
        "🔌 Electricity Consumption Predictor",
        "🐳 Docker Remote Controller",
        "📦 Kubernetes Remote Controller",
        "💻 Linux Command Runner",
        "🤖 Gradio App Launcher"
    ])

    if core == "🔌 Electricity Consumption Predictor":
        st.subheader("🔌 Monthly Electricity Consumption Predictor")
        st.markdown("Estimate your monthly electricity usage based on appliance data.")
        num_appliances = st.number_input("Number of appliances:", min_value=1, max_value=20, value=1)

        appliance_data = []
        total_daily_kwh = 0

        for i in range(num_appliances):
            st.markdown(f"#### Appliance {i+1}")
            name = st.text_input(f"Name", key=f"name_{i}")
            power = st.number_input(f"Power (Watts)", min_value=1.0, value=100.0, key=f"power_{i}")
            hours = st.number_input(f"Hours per day", min_value=0.0, value=1.0, key=f"hours_{i}")
            qty = st.number_input(f"Quantity", min_value=1, value=1, key=f"qty_{i}")
            daily_kwh = (power * hours * qty) / 1000
            total_daily_kwh += daily_kwh

            appliance_data.append({
                "name": name or f"Appliance {i+1}",
                "power": power,
                "hours": hours,
                "qty": qty,
                "daily_kwh": daily_kwh
            })

        cost_per_kwh = st.number_input("Cost per unit (optional)", min_value=0.0, value=0.0, step=0.01)

        if st.button("Calculate"):
            monthly_kwh = total_daily_kwh * 30
            st.success(f"📆 Monthly Consumption: {monthly_kwh:.2f} kWh")
            if cost_per_kwh > 0:
                estimated_cost = monthly_kwh * cost_per_kwh
                st.info(f"💸 Estimated Bill: ₹{estimated_cost:.2f}")

            st.markdown("### 📊 Appliance Breakdown")
            for item in appliance_data:
                st.markdown(f"- **{item['name']}**: {item['daily_kwh']:.2f} kWh/day ({item['qty']}x, {item['hours']} hrs, {item['power']}W)")

    elif core == "🐳 Docker Remote Controller":
        st.subheader("🐳 Docker Controller via SSH")
        host = st.text_input("Remote Host")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        command = st.text_area("Docker Command", "docker ps")
        if st.button("Run Docker Command"):
            try:
                ssh = paramiko.SSHClient()
                ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                ssh.connect(hostname=host, username=username, password=password)
                stdin, stdout, stderr = ssh.exec_command(command)
                st.code(stdout.read().decode())
                ssh.close()
            except Exception as e:
                st.error(f"Error: {e}")

    elif core == "📦 Kubernetes Remote Controller":
        st.subheader("📦 Kubernetes Controller via SSH")
        host = st.text_input("Remote Host (K8s Master)", key="k8s_host")
        username = st.text_input("Username", key="k8s_user")
        password = st.text_input("Password", type="password", key="k8s_pass")
        command = st.text_area("Kubernetes Command", "kubectl get pods -A", key="k8s_cmd")
        if st.button("Run Kubernetes Command"):
            try:
                ssh = paramiko.SSHClient()
                ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                ssh.connect(hostname=host, username=username, password=password)
                stdin, stdout, stderr = ssh.exec_command(command)
                st.code(stdout.read().decode())
                err = stderr.read().decode()
                if err:
                    st.warning(f"Warnings/Errors:\n{err}")
                ssh.close()
            except Exception as e:
                st.error(f"Error: {e}")

    elif core == "💻 Linux Command Runner":
        st.subheader("💻 Linux Command via SSH")
        host = st.text_input("Remote Host")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        command = st.text_area("Linux Command", "ls -l")
        if st.button("Run Command"):
            try:
                ssh = paramiko.SSHClient()
                ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                ssh.connect(hostname=host, username=username, password=password)
                st.code(ssh.exec_command(command)[1].read().decode())
                ssh.close()
            except Exception as e:
                st.error(f"Error: {e}")

    elif core == "🤖 Gradio App Launcher":
        st.subheader("🤖 Gemini Pharmacist Assistant")
        st.markdown("Launches your Gradio Gemini app.")
        if st.button("Launch Gemini Gradio App"):
            try:
                subprocess.Popen(["python", "apps/gradio_launcher.py"])
                st.success("✅ Gradio app launched at http://localhost:7860")
                st.markdown(
                    '<a href="http://localhost:7860" target="_blank">'
                    '<button style="padding:10px 20px;">🌐 Open Gradio App</button>'
                    '</a>',
                    unsafe_allow_html=True
                )
            except Exception as e:
                st.error(f"Launch failed: {e}")

# ---------------------------- Python Projects ----------------------------
elif section == "🐍 Python Projects":
    st.header("🐍 Python Projects")
    project = st.selectbox("Select a Python Project", [
        "Gmail Sender", "WhatsApp Sender", "Digital Image Creator",
        "Instagram Uploader", "Website Downloader", "RAM Monitor", "Call & SMS Sender"
    ])

    if project == "Gmail Sender":
        from apps.gmail_sender import run
        run()
    elif project == "WhatsApp Sender":
        from apps.whatsapp_sender import run
        run()
    elif project == "Digital Image Creator":
        from apps.digital_image_creator import run
        run()
    elif project == "Instagram Uploader":
        from apps.instagram_uploader import run
        run()
    elif project == "Website Downloader":
        from apps.website_downloader import run
        run()
    elif project == "RAM Monitor":
        from apps.ram_monitor import run
        run()
    elif project == "Call & SMS Sender":
        from apps.call_sms import run
        run()

# ---------------------------- AWS Projects ----------------------------
elif section == "☁️ AWS Projects":
    st.header("☁️ AWS Automation")
    aws_project = st.selectbox("Select AWS Project", [
        "IAM User Creator", "S3 Uploader", "EC2 Controller", "Gesture EC2 Launcher"
    ])

    if aws_project == "IAM User Creator":
        from apps.aws_iam_user import run
        run()
    elif aws_project == "S3 Uploader":
        from apps.aws_s3_uploader import run
        run()
    elif aws_project == "EC2 Controller":
        from apps.ec2_control import run
        run()
    elif aws_project == "Gesture EC2 Launcher":
        from apps.gesture_ec2_launcher import run
        run()

# ---------------------------- JavaScript Projects ----------------------------
elif section == "📸 JavaScript Projects":
    st.header("📸 JavaScript Tools")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📸 Webcam Photo")
        if st.button("Launch Webcam"):
            with open("static/clickphoto.html") as f:
                components.html(f.read(), height=500)

    with col2:
        st.markdown("### 📍 Location Tracker")
        if st.button("Launch Location"):
            with open("static/location.html") as f:
                components.html(f.read(), height=600)

    with col3:
        st.markdown("### 💬 WhatsApp Web Sender")
        if st.button("Launch WhatsApp"):
            with open("static/sendwhatsapp.html") as f:
                components.html(f.read(), height=400)

    st.markdown("---")
    st.markdown("#### 📧 React Email Sender")
    st.markdown(
        '<a href="http://localhost:3000" target="_blank">'
        '<button style="padding:10px 20px; background:#00bcd4; color:white;">🚀 Open React App</button>'
        '</a>',
        unsafe_allow_html=True
    )









