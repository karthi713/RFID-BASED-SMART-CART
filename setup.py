from setuptools import setup, find_packages

setup(
    name="smart-billing-system",
    version="1.0.0",
    description="Mobile-friendly Streamlit billing system with real-time product scanning",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "streamlit==1.28.1",
        "requests==2.31.0",
        "pandas>=1.3.0",
        "streamlit-autorefresh==0.0.5",
    ],
    python_requires=">=3.8",
)
