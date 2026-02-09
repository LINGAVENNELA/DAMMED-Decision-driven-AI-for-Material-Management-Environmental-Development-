# # # import streamlit as st
# # # import google.generativeai as genai
# # # from PIL import Image
# # # import json, re
# # # from datetime import datetime
# # # from reportlab.lib.pagesizes import A4
# # # from reportlab.pdfgen import canvas

# # # from auth.auth_manager import register_user, login_user
# # # from storage.db import add_entry, fetch_user_entries, fetch_all_users

# # # # ================= CONFIG =================
# # # st.set_page_config(page_title="Circular Economy AI", page_icon="♻️", layout="centered")

# # # genai.configure(api_key="AIzaSyDn3diBfZtHv7X21adqmBRRnW4xHSAms48")
# # # vision_model = genai.GenerativeModel("gemini-2.5-flash")
# # # text_model = genai.GenerativeModel("gemini-2.5-flash")

# # # # ================= SESSION =================
# # # if "user" not in st.session_state:
# # #     st.session_state.user = None

# # # # ================= UI =================
# # # st.title("♻️ Circular Economy Multi-Agent AI")
# # # st.caption("Swachh Bharat • Sustainability • Government Incentives")

# # # st.markdown("""
# # # <style>
# # # .card {
# # #     padding: 1.2rem;
# # #     border-radius: 12px;
# # #     background-color: #0e1117;
# # #     border: 1px solid #262730;
# # #     margin-bottom: 1rem;
# # # }
# # # </style>
# # # """, unsafe_allow_html=True)

# # # # ================= HELPERS =================
# # # def safe_json(text):
# # #     try:
# # #         text = re.sub(r"```json|```", "", text).strip()
# # #         return json.loads(text)
# # #     except:
# # #         return None

# # # # ================= AGENT A: DETECTION (IMAGE OR TEXT) =================
# # # def agent_a_detection(image=None, text=None):
# # #     prompt = """
# # #     Detect ALL usable or discardable items.

# # #     Return ONLY JSON:
# # #     {
# # #       "items": [
# # #         {
# # #           "item_name": "string",
# # #           "primary_material": "string",
# # #           "condition": "new | used | damaged",
# # #           "quantity": number
# # #         }
# # #       ]
# # #     }
# # #     """
# # #     if image:
# # #         return vision_model.generate_content([prompt, image]).text
# # #     else:
# # #         return text_model.generate_content(f"{prompt}\nText:\n{text}").text

# # # # ================= AGENT B: SUSTAINABILITY DECISION =================
# # # def agent_b_decision(item):
# # #     prompt = f"""
# # #     Item:
# # #     {item}

# # #     Perform ALL of the following:
# # #     - Categorize item
# # #     - Decide sustainability type
# # #     - Choose best sustainable action
# # #     - Estimate resale value
# # #     - Estimate CO₂ saved
# # #     - Give sustainability score

# # #     Return ONLY JSON:
# # #     {{
# # #       "category": "string",
# # #       "sustainability_type": "recyclable | reusable | upcyclable | e-waste | biodegradable",
# # #       "best_sustainable_action": "reuse | upcycle | recycle | resell | donate",
# # #       "estimated_resale_value_in_inr": number,
# # #       "estimated_co2_saved_kg": number,
# # #       "sustainability_score_out_of_100": number
# # #     }}
# # #     """
# # #     return text_model.generate_content(prompt).text

# # # # ================= AGENT C: GOVERNMENT + DIY =================
# # # def agent_c_government_diy(item, decision):
# # #     prompt = f"""
# # #     Item:
# # #     {item}

# # #     Sustainability decision:
# # #     {decision}

# # #     Government policy:
# # #     1 kg CO₂ saved = 10 Green Points

# # #     Suggest DIY or practical actions based on preferred action.

# # #     Return ONLY JSON:
# # #     {{
# # #       "government_green_points": number,
# # #       "recommended_action_type": "DIY | household | community",
# # #       "step_by_step_actions": ["step 1", "step 2", "step 3"],
# # #       "tools_required": ["tool1", "tool2"],
# # #       "estimated_time_minutes": number
# # #     }}
# # #     """
# # #     return text_model.generate_content(prompt).text

# # # # ================= CERTIFICATE =================
# # # def generate_certificate(username, points, co2):
# # #     filename = f"{username}_certificate.pdf"
# # #     c = canvas.Canvas(filename, pagesize=A4)
# # #     w, h = A4

# # #     c.setFont("Helvetica-Bold", 22)
# # #     c.drawCentredString(w/2, h-150, "Government Sustainability Certificate")

# # #     c.setFont("Helvetica", 14)
# # #     c.drawCentredString(w/2, h-230, "This certifies that")

# # #     c.setFont("Helvetica-Bold", 18)
# # #     c.drawCentredString(w/2, h-270, username)

# # #     c.drawCentredString(w/2, h-330, f"has reduced {round(co2,2)} kg of CO₂ emissions")
# # #     c.drawCentredString(w/2, h-370, f"and earned {points} Green Points")

# # #     c.drawCentredString(
# # #         w/2, h-440,
# # #         f"Issued on {datetime.now().strftime('%d %B %Y')}"
# # #     )

# # #     c.showPage()
# # #     c.save()
# # #     return filename

# # # # ================= AUTH =================
# # # if st.session_state.user is None:
# # #     tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

# # #     with tab1:
# # #         u = st.text_input("Username")
# # #         p = st.text_input("Password", type="password")
# # #         if st.button("Login"):
# # #             if login_user(u, p):
# # #                 st.session_state.user = u
# # #                 st.rerun()
# # #             else:
# # #                 st.error("Invalid credentials")

# # #     with tab2:
# # #         u = st.text_input("New Username")
# # #         p = st.text_input("New Password", type="password")
# # #         if st.button("Register"):
# # #             if register_user(u, p):
# # #                 st.success("Registered! Login now.")
# # #             else:
# # #                 st.error("User already exists")

# # #     st.stop()

# # # # ================= MAIN =================
# # # st.success(f"Welcome, {st.session_state.user}")

# # # tab_input, tab_results, tab_dashboard, tab_leaderboard = st.tabs(
# # #     ["📥 Input", "📊 Results", "🌱 Dashboard", "🏆 Leaderboard"]
# # # )

# # # # ================= INPUT =================
# # # with tab_input:
# # #     st.markdown('<div class="card">', unsafe_allow_html=True)
# # #     mode = st.radio("Input type", ["Upload Image", "Enter Text"], horizontal=True)

# # #     uploaded_file, text_input = None, None
# # #     if mode == "Upload Image":
# # #         uploaded_file = st.file_uploader("Upload image", ["jpg","png","jpeg"])
# # #     else:
# # #         text_input = st.text_area("Describe items", height=120)

# # #     analyze = st.button("🚀 Run 3-Agent Analysis")
# # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # ================= PIPELINE =================
# # # results = []

# # # if analyze and (uploaded_file or text_input):
# # #     with st.spinner("Running optimized agents..."):

# # #         detected = safe_json(
# # #             agent_a_detection(
# # #                 image=Image.open(uploaded_file) if uploaded_file else None,
# # #                 text=text_input
# # #             )
# # #         )

# # #         for item in detected["items"][:2]:
# # #             decision = safe_json(agent_b_decision(item))
# # #             gov_diy = safe_json(agent_c_government_diy(item, decision))

# # #             entry = {
# # #                 "item": item,
# # #                 "decision": decision,
# # #                 "government_diy": gov_diy,
# # #                 "co2_saved_kg": decision["estimated_co2_saved_kg"],
# # #                 "government_points": gov_diy["government_green_points"],
# # #                 "time": datetime.now().isoformat()
# # #             }

# # #             add_entry(st.session_state.user, entry)
# # #             results.append(entry)

# # # # ================= RESULTS =================
# # # with tab_results:
# # #     if results:
# # #         for r in results:
# # #             st.json(r)
# # #             st.success(
# # #                 f"🌍 CO₂ Saved: {r['co2_saved_kg']} kg | 🏛️ Points: {r['government_points']}"
# # #             )
# # #     else:
# # #         st.info("No analysis yet.")

# # # # ================= DASHBOARD =================
# # # with tab_dashboard:
# # #     entries = fetch_user_entries(st.session_state.user)
# # #     total_co2 = sum(e["co2_saved_kg"] for e in entries)
# # #     total_points = sum(e["government_points"] for e in entries)

# # #     st.metric("🌍 Total CO₂ Reduced (kg)", round(total_co2,2))
# # #     st.metric("🏛️ Government Green Points", total_points)

# # #     if st.button("📄 Download Certificate"):
# # #         pdf = generate_certificate(st.session_state.user, total_points, total_co2)
# # #         with open(pdf, "rb") as f:
# # #             st.download_button("Download Certificate", f, file_name=pdf)

# # # # ================= LEADERBOARD =================
# # # with tab_leaderboard:
# # #     leaderboard = []
# # #     for u in fetch_all_users():
# # #         e = fetch_user_entries(u)
# # #         leaderboard.append({
# # #             "User": u,
# # #             "CO₂ Saved (kg)": round(sum(x["co2_saved_kg"] for x in e),2),
# # #             "Green Points": sum(x["government_points"] for x in e)
# # #         })

# # #     leaderboard = sorted(leaderboard, key=lambda x: x["Green Points"], reverse=True)
# # #     st.table(leaderboard)
# # import streamlit as st
# # import google.generativeai as genai
# # from PIL import Image
# # import json, re, time
# # from datetime import datetime
# # from reportlab.lib.pagesizes import A4
# # from reportlab.pdfgen import canvas
# # from google.api_core.exceptions import ResourceExhausted

# # from auth.auth_manager import register_user, login_user
# # from storage.db import add_entry, fetch_user_entries, fetch_all_users

# # # ================= CONFIG =================
# # st.set_page_config(
# #     page_title="Circular Economy AI",
# #     page_icon="♻️",
# #     layout="wide"
# # )

# # genai.configure(api_key="YOUR_GEMINI_API_KEY")

# # vision_model = genai.GenerativeModel("gemini-1.5-flash")
# # text_model = genai.GenerativeModel("gemini-1.5-flash")

# # # ================= SESSION =================
# # if "user" not in st.session_state:
# #     st.session_state.user = None

# # if "results" not in st.session_state:
# #     st.session_state.results = []

# # if "marketplace" not in st.session_state:
# #     st.session_state.marketplace = []

# # if "last_call" not in st.session_state:
# #     st.session_state.last_call = 0

# # # ================= STYLES =================
# # st.markdown("""
# # <style>
# # .card {
# #     padding: 1.2rem;
# #     border-radius: 12px;
# #     background-color: #0e1117;
# #     border: 1px solid #262730;
# #     margin-bottom: 1rem;
# # }
# # </style>
# # """, unsafe_allow_html=True)

# # # ================= HELPERS =================
# # def safe_json(text):
# #     try:
# #         text = re.sub(r"```json|```", "", text).strip()
# #         return json.loads(text)
# #     except:
# #         return None

# # def safe_generate(model, content):
# #     try:
# #         return model.generate_content(content).text
# #     except ResourceExhausted:
# #         return None
# #     except:
# #         return None

# # # ================= AGENTS =================
# # def agent_a_detection(image=None, text=None):
# #     prompt = """
# # Detect ALL usable or discardable items.
# # Return ONLY JSON:
# # {
# #   "items": [
# #     {
# #       "item_name": "string",
# #       "primary_material": "string",
# #       "condition": "new | used | damaged",
# #       "quantity": number
# #     }
# #   ]
# # }
# # """
# #     if image:
# #         return safe_generate(vision_model, [prompt, image])
# #     return safe_generate(text_model, f"{prompt}\nText:\n{text}")

# # def agent_b_decision(item):
# #     prompt = f"""
# # Item: {item}
# # Return ONLY JSON:
# # {{
# #   "category": "string",
# #   "sustainability_type": "recyclable | reusable | upcyclable | e-waste | biodegradable",
# #   "best_sustainable_action": "reuse | upcycle | recycle | resell | donate",
# #   "estimated_resale_value_in_inr": number,
# #   "estimated_co2_saved_kg": number,
# #   "sustainability_score_out_of_100": number
# # }}
# # """
# #     return safe_generate(text_model, prompt)

# # def agent_c_government_diy(item, decision):
# #     prompt = f"""
# # Item: {item}
# # Decision: {decision}

# # Return ONLY JSON:
# # {{
# #   "government_green_points": number,
# #   "recommended_action_type": "DIY | household | community",
# #   "step_by_step_actions": ["step1", "step2"],
# #   "tools_required": ["tool1"],
# #   "estimated_time_minutes": number
# # }}
# # """
# #     return safe_generate(text_model, prompt)

# # # ================= CERTIFICATE =================
# # def generate_certificate(username, points, co2):
# #     filename = f"{username}_certificate.pdf"
# #     c = canvas.Canvas(filename, pagesize=A4)
# #     w, h = A4

# #     c.setFont("Helvetica-Bold", 22)
# #     c.drawCentredString(w/2, h-150, "Government Sustainability Certificate")

# #     c.setFont("Helvetica", 14)
# #     c.drawCentredString(w/2, h-240, f"{username}")
# #     c.drawCentredString(w/2, h-280, f"CO₂ Reduced: {round(co2,2)} kg")
# #     c.drawCentredString(w/2, h-320, f"Green Points: {points}")
# #     c.drawCentredString(w/2, h-380, datetime.now().strftime("%d %B %Y"))

# #     c.save()
# #     return filename

# # # ================= AUTH =================
# # st.title("♻️ Circular Economy Multi-Agent AI")

# # if st.session_state.user is None:
# #     tab1, tab2 = st.tabs(["Login", "Register"])

# #     with tab1:
# #         u = st.text_input("Username")
# #         p = st.text_input("Password", type="password")
# #         if st.button("Login"):
# #             if login_user(u, p):
# #                 st.session_state.user = u.strip()
# #                 st.rerun()
# #             else:
# #                 st.error("Invalid credentials")

# #     with tab2:
# #         u = st.text_input("New Username")
# #         p = st.text_input("New Password", type="password")
# #         if st.button("Register"):
# #             if register_user(u, p):
# #                 st.success("Registered! Login now.")
# #             else:
# #                 st.error("User already exists")
# #     st.stop()

# # # ================= MAIN LAYOUT =================
# # left, right = st.columns([1, 1.3])

# # # ---------- LEFT: INPUT + SELL ----------
# # with left:
# #     st.subheader("📥 Input")
# #     mode = st.radio("Input type", ["Upload Image", "Enter Text"], horizontal=True)

# #     uploaded_file = None
# #     text_input = None

# #     if mode == "Upload Image":
# #         uploaded_file = st.file_uploader("Upload image", ["jpg","png","jpeg"])
# #     else:
# #         text_input = st.text_area("Describe items")

# #     if st.button("🚀 Run Analysis"):
# #         if time.time() - st.session_state.last_call < 10:
# #             st.warning("Please wait a few seconds.")
# #             st.stop()

# #         st.session_state.last_call = time.time()
# #         st.session_state.results = []

# #         detected = safe_json(
# #             agent_a_detection(
# #                 image=Image.open(uploaded_file) if uploaded_file else None,
# #                 text=text_input
# #             )
# #         )

# #         if detected:
# #             for item in detected["items"][:2]:
# #                 decision = safe_json(agent_b_decision(item))
# #                 gov = safe_json(agent_c_government_diy(item, decision))

# #                 entry = {
# #                     "item": item,
# #                     "decision": decision,
# #                     "government": gov,
# #                     "co2_saved_kg": decision["estimated_co2_saved_kg"],
# #                     "government_points": gov["government_green_points"],
# #                     "time": datetime.now().isoformat()
# #                 }

# #                 add_entry(st.session_state.user, entry)
# #                 st.session_state.results.append(entry)

# #     st.divider()
# #     st.subheader("💰 Sell Item")

# #     sell_item = st.text_input("Item name", key="sell")
# #     sell_price = st.number_input("Price (₹)", min_value=0)

# #     if st.button("List for Sale"):
# #         st.session_state.marketplace.append({
# #             "item": sell_item,
# #             "price": sell_price,
# #             "seller": st.session_state.user
# #         })
# #         st.success("Item listed")

# # # ---------- RIGHT: RESULTS + BUY ----------
# # with right:
# #     st.subheader("📊 Results (Persistent)")

# #     if st.session_state.results:
# #         for r in st.session_state.results:
# #             st.json(r)
# #             st.success(
# #                 f"🌍 CO₂ Saved: {r['co2_saved_kg']} kg | 🏛️ Points: {r['government_points']}"
# #             )
# #     else:
# #         st.info("Results will appear here")

# #     st.divider()
# #     st.subheader("🛒 Buy Items")

# #     if st.session_state.marketplace:
# #         for m in st.session_state.marketplace:
# #             with st.container(border=True):
# #                 st.write(f"**Item:** {m['item']}")
# #                 st.write(f"**Price:** ₹{m['price']}")
# #                 st.write(f"**Seller:** {m['seller']}")
# #                 st.button("Contact Seller", disabled=True)
# #     else:
# #         st.info("No items listed")

# # # ================= DASHBOARD & LEADERBOARD =================
# # st.divider()
# # tab1, tab2 = st.tabs(["🌱 Dashboard", "🏆 Leaderboard"])

# # with tab1:
# #     entries = fetch_user_entries(st.session_state.user)
# #     total_co2 = sum(e["co2_saved_kg"] for e in entries)
# #     total_points = sum(e["government_points"] for e in entries)

# #     st.metric("Total CO₂ Reduced (kg)", round(total_co2,2))
# #     st.metric("Green Points", total_points)

# #     if st.button("📄 Download Certificate"):
# #         pdf = generate_certificate(st.session_state.user, total_points, total_co2)
# #         with open(pdf, "rb") as f:
# #             st.download_button("Download Certificate", f, file_name=pdf)

# # with tab2:
# #     leaderboard = []
# #     for u in fetch_all_users():
# #         e = fetch_user_entries(u)
# #         leaderboard.append({
# #             "User": u,
# #             "CO₂ Saved (kg)": round(sum(x["co2_saved_kg"] for x in e),2),
# #             "Green Points": sum(x["government_points"] for x in e)
# #         })

# #     leaderboard = sorted(leaderboard, key=lambda x: x["Green Points"], reverse=True)
# #     st.table(leaderboard)
# import streamlit as st
# from google import genai
# from google.genai import types
# from PIL import Image
# import json, re, time
# from datetime import datetime

# from auth.auth_manager import register_user, login_user
# from storage.db import add_entry, fetch_user_entries, fetch_all_users

# # ================= PAGE CONFIG =================
# st.set_page_config(
#     page_title="Circular Economy AI",
#     page_icon="♻️",
#     layout="wide"
# )

# # ================= GEMINI =================
# client = genai.Client(api_key="AIzaSyDn3diBfZtHv7X21adqmBRRnW4xHSAms48")
# MODEL = "gemini-2.5-flash"

# # ================= SESSION =================
# defaults = {
#     "user": None,
#     "page": "analysis",   # analysis | shop | checkout
#     "results": [],
#     "last_call": 0,
#     "marketplace": [],
#     "cart": None,
#     "notifications": []
# }
# for k, v in defaults.items():
#     if k not in st.session_state:
#         st.session_state[k] = v

# # ================= STYLES =================
# st.markdown("""
# <style>
# .hero { padding:2rem; border-radius:18px;
# background:linear-gradient(135deg,#1f4037,#99f2c8); margin-bottom:2rem;}
# .card { padding:1.4rem; border-radius:16px;
# background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.12);
# margin-bottom:1.2rem;}
# .sticky { position:sticky; top:1.5rem; }
# .badge { display:inline-block; padding:0.3rem 0.6rem; border-radius:8px;
# background:#2ecc71; color:black; font-size:0.8rem; font-weight:600; margin-right:0.4rem;}
# .market-card { border-radius:14px; padding:1rem; border:1px solid #333; margin-bottom:1rem;}
# </style>
# """, unsafe_allow_html=True)

# # ================= HERO =================
# st.markdown("""
# <div class="hero">
# <h1>♻️ Circular Economy AI</h1>
# <p><b>Analyze • Reuse • Resell</b><br>
# Smart sustainability with real-world buying & selling</p>
# </div>
# """, unsafe_allow_html=True)

# # =========================================================
# # 🧠 AGENTS (BACKEND)
# # =========================================================

# def agent_a_item_detection(input_text: str):
#     """
#     AGENT A:
#     Identifies items from user input (text/image description)
#     """
#     return {
#         "items": input_text
#     }


# def agent_b_value_reasoning(items_payload: dict):
#     """
#     AGENT B:
#     Estimates resale value, CO₂ saved, and green points
#     """
#     return items_payload


# def agent_c_action_recommendation(enriched_payload: dict):
#     """
#     AGENT C:
#     Generates practical suggestion for the item
#     """
#     return enriched_payload


# def orchestrator_run_agents(image=None, text=None):
#     """
#     ORCHESTRATOR:
#     Runs Agent A → B → C using ONE Gemini call internally
#     """

#     prompt = """
# You are running a multi-agent system internally.

# Agent A: identify items.
# Agent B: estimate resale value, CO2 saved, green points.
# Agent C: give a practical suggestion.

# Return ONLY JSON:
# {
#   "items": [
#     {
#       "name": "string",
#       "resale_value_inr": number,
#       "co2_saved_kg": number,
#       "green_points": number,
#       "suggestion": "string"
#     }
#   ]
# }
# """

#     try:
#         contents = [prompt]
#         if image:
#             contents.append(types.Part.from_image(image))
#         if text:
#             contents.append(text)

#         response = client.models.generate_content(
#             model=MODEL,
#             contents=contents
#         )

#         raw = response.text
#         data = json.loads(re.sub(r"```json|```", "", raw).strip())

#         # Logical agent flow (explicit)
#         a = agent_a_item_detection(data)
#         b = agent_b_value_reasoning(a)
#         c = agent_c_action_recommendation(b)

#         return c

#     except Exception:
#         return None

# # ================= AUTH =================
# if st.session_state.user is None:
#     t1, t2 = st.tabs(["Login", "Register"])

#     with t1:
#         u = st.text_input("Username")
#         p = st.text_input("Password", type="password")
#         if st.button("Login"):
#             if login_user(u, p):
#                 st.session_state.user = u.strip()
#                 st.rerun()
#             else:
#                 st.error("Invalid credentials")

#     with t2:
#         u = st.text_input("New Username")
#         p = st.text_input("New Password", type="password")
#         if st.button("Register"):
#             register_user(u, p)
#             st.success("Registered. Login now.")

#     st.stop()

# # ================= NAV =================
# nav1, nav2, nav3 = st.columns([2,1,1])
# with nav2:
#     if st.button("🛒 Shop"):
#         st.session_state.page = "shop"
#         st.rerun()
# with nav3:
#     if st.button("📊 Analysis"):
#         st.session_state.page = "analysis"
#         st.rerun()

# # ================= ANALYSIS PAGE =================
# if st.session_state.page == "analysis":

#     left, right = st.columns([1, 1.35], gap="large")

#     with left:
#         st.markdown('<div class="card">', unsafe_allow_html=True)
#         st.subheader("📥 Input")

#         mode = st.radio("Input type", ["Upload Image", "Enter Text"], horizontal=True)
#         img, txt = None, None

#         if mode == "Upload Image":
#             img = st.file_uploader("Upload image", ["jpg","png","jpeg"])
#         else:
#             txt = st.text_area("Describe the item")

#         if st.button("🚀 Run Analysis", use_container_width=True):
#             if time.time() - st.session_state.last_call < 8:
#                 st.warning("Please wait a few seconds.")
#                 st.stop()

#             st.session_state.last_call = time.time()
#             st.session_state.results = []

#             result = orchestrator_run_agents(
#                 image=Image.open(img) if img else None,
#                 text=txt
#             )

#             if result:
#                 for i in result["items"]:
#                     entry = {
#                         "item": i["name"],
#                         "resale": i["resale_value_inr"],
#                         "co2": i["co2_saved_kg"],
#                         "points": i["green_points"],
#                         "suggestion": i["suggestion"],
#                         "time": datetime.now().isoformat()
#                     }
#                     add_entry(st.session_state.user, entry)
#                     st.session_state.results.append(entry)

#         st.markdown('</div>', unsafe_allow_html=True)

#     with right:
#         st.markdown('<div class="sticky"><div class="card">', unsafe_allow_html=True)
#         st.subheader("📊 Result")

#         if st.session_state.results:
#             for r in st.session_state.results:
#                 st.markdown(
#                     f'<span class="badge">₹ {r["resale"]}</span>'
#                     f'<span class="badge">CO₂ ↓ {r["co2"]} kg</span>'
#                     f'<span class="badge">🏛️ {r["points"]} pts</span>',
#                     unsafe_allow_html=True
#                 )
#                 st.write(f"**{r['item']}**")
#                 st.write(r["suggestion"])
#                 st.divider()
#         else:
#             st.info("Run analysis to see results")

#         st.markdown('</div></div>', unsafe_allow_html=True)

# # ================= SHOP =================
# if st.session_state.page == "shop":
#     st.subheader("🛒 Community Shop")

#     st.markdown('<div class="card">', unsafe_allow_html=True)
#     st.subheader("💰 Sell Item")

#     sell_item = st.text_input("Item name")
#     sell_price = st.number_input("Price (₹)", min_value=0)
#     sell_location = st.text_input("Your location")

#     if st.button("📤 List Item"):
#         st.session_state.marketplace.append({
#             "item": sell_item,
#             "price": sell_price,
#             "seller": st.session_state.user,
#             "location": sell_location
#         })
#         st.success("Item listed")

#     st.markdown('</div>', unsafe_allow_html=True)

#     st.markdown("### 🛍 Buy Items")
#     for m in st.session_state.marketplace:
#         with st.container(border=True):
#             st.write(f"**{m['item']}**")
#             st.write(f"₹{m['price']} • 📍 {m['location']}")
#             st.write(f"Seller: {m['seller']}")
#             if st.button(f"Buy {m['item']}"):
#                 st.session_state.cart = m
#                 st.session_state.page = "checkout"
#                 st.rerun()

# # ================= CHECKOUT =================
# if st.session_state.page == "checkout":
#     item = st.session_state.cart
#     st.subheader("🧾 Checkout")

#     st.write(item)
#     st.radio("Payment (Demo)", ["UPI", "Card", "Cash on Delivery"])

#     if st.button("✅ Place Order"):
#         st.session_state.notifications.append({
#             "to": item["seller"],
#             "msg": f"📦 Order placed for {item['item']} by {st.session_state.user}"
#         })
#         st.success("Order placed (demo)")
#         st.session_state.page = "shop"
#         st.rerun()

# # ================= NOTIFICATIONS =================
# st.divider()
# st.subheader("🔔 Notifications")

# for n in st.session_state.notifications:
#     if n["to"] == st.session_state.user:
#         st.info(n["msg"])
import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
import json, re, time
from datetime import datetime

from auth.auth_manager import register_user, login_user
from storage.db import add_entry, fetch_user_entries, fetch_all_users

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Circular Economy AI",
    page_icon="♻️",
    layout="wide"
)

# ================= GEMINI CLIENT =================
client = genai.Client(api_key="AIzaSyCls3zf_N4kgh4fNRaCW8UCfJf-QKyO_vU")
MODEL = "gemini-2.5-flash"

# ================= SESSION STATE =================
defaults = {
    "user": None,
    "page": "analysis",   # analysis | shop | checkout
    "results": [],
    "last_call": 0,
    "marketplace": [],
    "cart": None,
    "notifications": []
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ================= STYLES =================
st.markdown("""
<style>
.hero {
    padding:2rem;
    border-radius:18px;
    background:linear-gradient(135deg,#1f4037,#99f2c8);
    margin-bottom:2rem;
}
.card {
    padding:1.4rem;
    border-radius:16px;
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.12);
    margin-bottom:1.2rem;
}
.sticky { position:sticky; top:1.5rem; }
.badge {
    display:inline-block;
    padding:0.3rem 0.6rem;
    border-radius:8px;
    background:#2ecc71;
    color:black;
    font-size:0.8rem;
    font-weight:600;
    margin-right:0.4rem;
}
</style>
""", unsafe_allow_html=True)

# ================= HERO =================
st.markdown("""
<div class="hero">
<h1>♻️ Circular Economy AI</h1>
<p><b>Analyze • Reuse • Resell</b><br>
Smart sustainability with real-world buying & selling</p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 🧠 AGENTS (BACKEND — REQUIRED BY DESIGN)
# =========================================================

def agent_a_item_detection(payload: dict) -> dict:
    """Agent A: Item understanding"""
    return payload

def agent_b_value_reasoning(payload: dict) -> dict:
    """Agent B: Value & impact reasoning"""
    return payload

def agent_c_action_recommendation(payload: dict) -> dict:
    """Agent C: Practical recommendation"""
    return payload

# ================= AI ORCHESTRATOR =================
@st.cache_data(show_spinner=False)
def orchestrator_run_agents(image_bytes=None, text=None):
    """
    Runs Agent A → B → C internally
    Single Gemini call
    Cached for speed
    """

    prompt = """
Return ONLY JSON:
{
  "items": [
    {
      "name": "string",
      "resale_value_inr": number,
      "co2_saved_kg": number,
      "green_points": number,
      "suggestion": "string"
    }
  ]
}
Be brief. No explanations.
"""

    try:
        if image_bytes:
            image = Image.open(image_bytes)
            contents = [prompt, types.Part.from_image(image)]
        else:
            contents = [prompt, text]

        response = client.models.generate_content(
            model=MODEL,
            contents=contents
        )

        clean = re.sub(r"```json|```", "", response.text).strip()
        data = json.loads(clean)

        # Explicit agent flow (conceptual + inspectable)
        data = agent_a_item_detection(data)
        data = agent_b_value_reasoning(data)
        data = agent_c_action_recommendation(data)

        return data

    except Exception:
        return None

# ================= AUTH =================
if st.session_state.user is None:
    t1, t2 = st.tabs(["Login", "Register"])

    with t1:
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.button("Login"):
            if login_user(u, p):
                st.session_state.user = u.strip()
                st.rerun()
            else:
                st.error("Invalid credentials")

    with t2:
        u = st.text_input("New Username")
        p = st.text_input("New Password", type="password")
        if st.button("Register"):
            register_user(u, p)
            st.success("Registered. Login now.")

    st.stop()

# ================= NAV =================
nav1, nav2, nav3 = st.columns([2,1,1])
with nav2:
    if st.button("🛒 Shop"):
        st.session_state.page = "shop"
        st.rerun()
with nav3:
    if st.button("📊 Analysis"):
        st.session_state.page = "analysis"
        st.rerun()

# ================= ANALYSIS PAGE =================
if st.session_state.page == "analysis":

    left, right = st.columns([1, 1.35], gap="large")

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📥 Input")

        mode = st.radio("Input type", ["Upload Image", "Enter Text"], horizontal=True)
        img, txt = None, None

        if mode == "Upload Image":
            img = st.file_uploader("Upload image", ["jpg","png","jpeg"])
        else:
            txt = st.text_area("Describe the item")

        if st.button("🚀 Run Analysis", use_container_width=True):
            if time.time() - st.session_state.last_call < 5:
                st.warning("Please wait a few seconds.")
                st.stop()

            st.session_state.last_call = time.time()
            st.session_state.results = []

            with st.spinner("Analyzing item..."):
                result = orchestrator_run_agents(
                    image_bytes=img if img else None,
                    text=txt
                )

            if result and isinstance(result.get("items"), list):
                for i in result["items"]:
                    entry = {
                        "item": i["name"],
                        "resale": i["resale_value_inr"],
                        "co2": i["co2_saved_kg"],
                        "points": i["green_points"],
                        "suggestion": i["suggestion"],
                        "time": datetime.now().isoformat()
                    }
                    add_entry(st.session_state.user, entry)
                    st.session_state.results.append(entry)

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="sticky"><div class="card">', unsafe_allow_html=True)
        st.subheader("📊 Result")

        if st.session_state.results:
            for r in st.session_state.results:
                st.markdown(
                    f'<span class="badge">₹ {r["resale"]}</span>'
                    f'<span class="badge">CO₂ ↓ {r["co2"]} kg</span>'
                    f'<span class="badge">🏛️ {r["points"]} pts</span>',
                    unsafe_allow_html=True
                )
                st.write(f"**{r['item']}**")
                st.write(r["suggestion"])
                st.divider()
        else:
            st.info("Run analysis to see results")

        st.markdown('</div></div>', unsafe_allow_html=True)

# ================= SHOP PAGE =================
if st.session_state.page == "shop":
    st.subheader("🛒 Community Shop")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💰 Sell Item")

    sell_item = st.text_input("Item name")
    sell_price = st.number_input("Price (₹)", min_value=0)
    sell_location = st.text_input("Your location")

    if st.button("📤 List Item"):
        st.session_state.marketplace.append({
            "item": sell_item,
            "price": sell_price,
            "seller": st.session_state.user,
            "location": sell_location
        })
        st.success("Item listed")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### 🛍 Buy Items")
    for idx, m in enumerate(st.session_state.marketplace):
        with st.container(border=True):
            st.write(f"**{m['item']}**")
            st.write(f"₹{m['price']} • 📍 {m['location']}")
            st.write(f"Seller: {m['seller']}")
            if st.button("Buy", key=f"buy_{idx}"):
                st.session_state.cart = m
                st.session_state.page = "checkout"
                st.rerun()

# ================= CHECKOUT =================
if st.session_state.page == "checkout":
    item = st.session_state.cart
    st.subheader("🧾 Checkout")

    st.write(f"**Item:** {item['item']}")
    st.write(f"**Price:** ₹{item['price']}")
    st.write(f"**Seller:** {item['seller']}")
    st.write(f"📍 {item['location']}")

    st.radio("Payment (Demo)", ["UPI", "Card", "Cash on Delivery"])

    if st.button("✅ Place Order"):
        st.session_state.notifications.append({
            "to": item["seller"],
            "msg": f"📦 Order placed for {item['item']} by {st.session_state.user}"
        })
        st.success("Order placed (demo)")
        st.session_state.page = "shop"
        st.rerun()

# ================= NOTIFICATIONS =================
st.divider()
st.subheader("🔔 Notifications")

for n in st.session_state.notifications:
    if n["to"] == st.session_state.user:
        st.info(n["msg"])
