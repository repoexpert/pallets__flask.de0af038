from setuptools import setup

setup(
    name="js_example",
    version="1.0.0",
    url="http://flask.pocoo.org/docs/patterns/jquery/",
    license="BSD",
    maintainer="Pallets team",
    maintainer_email="contact@palletsprojects.com",
    description="Demonstrates how to use Flask and JQuery.",
    packages=["js_example"],
    include_package_data=True,
    zip_safe=False,
    platforms="any",
    install_requires=["Flask"],
    classifiers=[
        "Environment :: Web Environment",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: BSD License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)