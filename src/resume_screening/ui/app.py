
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Resume Screening Platform",
    page_icon="📄",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

# ----------------------------------
# MAIN TITLE
# ----------------------------------

st.title("📄 Resume Screening Platform")
st.write("AI-powered resume screening using Google Gemini.")

single_tab, bulk_tab = st.tabs([
    "Single Resume Screening",
    "Bulk Resume Screening"
])


# ==================================
# TAB 1: SINGLE RESUME SCREENING
# ==================================

with single_tab:

    st.header("Single Resume Screening")

    st.write(
        "Upload an individual resume to evaluate it "
        "against the job description."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        key="single_resume"
    )

    if uploaded_file is not None:

        st.success(
            f"File uploaded successfully: {uploaded_file.name}"
        )

        if st.button("Process Resume", key="single_process"):

            with st.spinner("Analyzing resume... Please wait."):

                try:
                    response = requests.post(
                        f"{API_URL}/screening",
                        files={
                            "resume": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=120
                    )

                    if response.status_code == 200:

                        response_data = response.json()

                        st.success("Resume screening completed!")

                        # Candidate status
                        st.subheader("Screening Result")

                        status = response_data.get(
                            "candidate_status",
                            "Not available"
                        )

                        if status.lower() == "selected":
                            st.success(f"Candidate Status: {status}")
                        else:
                            st.error(f"Candidate Status: {status}")

                        # Evaluation reason
                        st.subheader("Evaluation Feedback")

                        st.write(
                            response_data.get(
                                "reason",
                                "No feedback available."
                            )
                        )

                        # Skill match percentage
                        st.subheader("Skill Match")

                        skill_percentage = response_data.get(
                            "skill_match_percentage",
                            0
                        )

                        st.metric(
                            label="Skill Match Percentage",
                            value=f"{skill_percentage}%"
                        )

                        st.progress(
                            max(
                                0,
                                min(100, int(skill_percentage))
                            ) / 100
                        )

                        # Matched skills
                        st.subheader("Matched Skills")

                        matched_skills = response_data.get(
                            "matched_skills",
                            []
                        )

                        if matched_skills:
                            st.write(", ".join(matched_skills))
                        else:
                            st.write("No matched skills found.")

                        # Experience
                        st.subheader("Experience")

                        st.write(
                            response_data.get(
                                "experience",
                                "Not available"
                            )
                        )

                        # Complete response
                        with st.expander("View Complete API Response"):
                            st.json(response_data)

                    else:

                        st.error(
                            f"Backend Error: HTTP {response.status_code}"
                        )

                        try:
                            st.json(response.json())
                        except ValueError:
                            st.code(response.text)

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to the backend. "
                        "Make sure FastAPI is running."
                    )

                except requests.exceptions.Timeout:

                    st.error("Request timed out. Please try again.")

                except Exception as error:

                    st.error(f"Unexpected error: {error}")


# ==================================
# TAB 2: BULK RESUME SCREENING
# ==================================

with bulk_tab:

    st.header("Bulk Resume Screening")

    st.write(
        "Screen multiple resumes automatically "
        "from a Google Drive folder."
    )

    # Google Drive folder input
    folder_input = st.text_input(
        "Google Drive Folder ID or URL",
        placeholder="Paste your Google Drive folder link here"
    )

    st.info(
        "The Google Drive folder must be accessible "
        "to the Google account authenticated by the backend."
    )

    st.subheader("Job Description")

    st.write(
        "Currently using the job description PDF "
        "configured in the backend."
    )

    st.success("job_description.pdf loaded from resources folder")

    # Start bulk screening
    if st.button("Start Bulk Screening", key="bulk_process"):

        if not folder_input.strip():

            st.warning("Please enter a Google Drive folder ID or URL.")

        else:

            # Extract folder ID from URL if necessary
            folder_id = folder_input.strip()

            if "drive.google.com" in folder_id:

                if "/folders/" in folder_id:
                    folder_id = folder_id.split("/folders/")[1].split("?")[0]
                else:
                    st.error("Invalid Google Drive folder URL.")
                    st.stop()

            with st.spinner(
                "Downloading and screening resumes... Please wait."
            ):

                try:

                    response = requests.post(
                        f"{API_URL}/bulk-screening",
                        data={
                            "folder_id": folder_id
                        },
                        timeout=600
                    )

                    if response.status_code == 200:

                        response_data = response.json()

                        results = response_data.get("results", [])

                        st.success("Bulk screening completed!")

                        # Summary metrics
                        total = response_data.get("total", 0)
                        successful = response_data.get("successful", 0)
                        failed = response_data.get("failed", 0)

                        selected = sum(
                            1
                            for result in results
                            if "error" not in result
                            and str(
                                result["result"].get(
                                    "candidate_status", ""
                                )
                            ).lower() == "selected"
                        )

                        rejected = sum(
                            1
                            for result in results
                            if "error" not in result
                            and str(
                                result["result"].get(
                                    "candidate_status", ""
                                )
                            ).lower() == "rejected"
                        )

                        st.subheader("Screening Summary")

                        col1, col2, col3, col4 = st.columns(4)

                        col1.metric("Total Resumes", total)
                        col2.metric("Successful", successful)
                        col3.metric("Selected", selected)
                        col4.metric("Rejected", rejected)

                        st.metric("Failed", failed)

                        # Candidate results table
                        st.subheader("Candidate Results")

                        table_data = []

                        for result in results:

                            if "error" in result:

                                table_data.append({
                                    "Resume": result.get(
                                        "filename", "Unknown"
                                    ),
                                    "Status": "Processing Failed",
                                    "Skill Match (%)": None,
                                    "Experience (Years)": None,
                                    "Matched Skills": "",
                                    "Reason": result["error"]
                                })

                            else:

                                candidate = result["result"]

                                table_data.append({
                                    "Resume": result.get(
                                        "filename", "Unknown"
                                    ),
                                    "Status": candidate.get(
                                        "candidate_status",
                                        "Not available"
                                    ),
                                    "Skill Match (%)": candidate.get(
                                        "skill_match_percentage", 0
                                    ),
                                    "Experience (Years)": candidate.get(
                                        "experience", "Not available"
                                    ),
                                    "Matched Skills": ", ".join(
                                        candidate.get(
                                            "matched_skills", []
                                        )
                                    ),
                                    "Reason": candidate.get(
                                        "reason", "No reason available"
                                    )
                                })

                        if table_data:

                            df = pd.DataFrame(table_data)

                            st.dataframe(
                                df,
                                use_container_width=True,
                                hide_index=True
                            )

                            # Individual candidate details
                            st.subheader("Individual Candidate Feedback")

                            for index, result in enumerate(results, start=1):

                                with st.expander(
                                    f"{index}. {result.get('filename', 'Unknown')}"
                                ):

                                    if "error" in result:

                                        st.error(result["error"])

                                    else:

                                        candidate = result["result"]

                                        st.write(
                                            "**Status:**",
                                            candidate.get(
                                                "candidate_status",
                                                "Not available"
                                            )
                                        )

                                        st.write(
                                            "**Reason:**",
                                            candidate.get(
                                                "reason",
                                                "No reason available"
                                            )
                                        )

                                        st.write(
                                            "**Skill Match:**",
                                            f"{candidate.get('skill_match_percentage', 0)}%"
                                        )

                                        st.write(
                                            "**Matched Skills:**",
                                            ", ".join(
                                                candidate.get(
                                                    "matched_skills", []
                                                )
                                            )
                                        )

                                        st.write(
                                            "**Experience:**",
                                            candidate.get(
                                                "experience",
                                                "Not available"
                                            ),
                                            "years"
                                        )

                                        with st.expander(
                                            "Complete Evaluation JSON"
                                        ):
                                            st.json(candidate)

                            # Excel export
                            excel_file = df.to_csv(
                                index=False
                            ).encode("utf-8-sig")

                            st.download_button(
                                label="Download Screening Results (CSV)",
                                data=excel_file,
                                file_name="bulk_screening_results.csv",
                                mime="text/csv"
                            )

                            st.caption(
                                "Screening recommendations should be reviewed "
                                "by HR before making hiring decisions."
                            )

                    else:

                        st.error(
                            f"Backend Error: HTTP {response.status_code}"
                        )

                        try:
                            st.json(response.json())
                        except ValueError:
                            st.code(response.text)

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to the backend. "
                        "Make sure FastAPI is running."
                    )

                except requests.exceptions.Timeout:

                    st.error(
                        "Bulk screening timed out. "
                        "Please check the backend logs."
                    )

                except Exception as error:

                    st.error(f"Unexpected error: {error}")
