
# Django Contact Form Project

## Overview

This Django project demonstrates how to implement a fully functional contact form using Django's form handling system, class-based views, and template inheritance. It focuses on modular structure, separation of concerns, and form validation logic.

---

## Project Structure

The project follows Django’s standard layout with additional structure for clarity:

* A Django project containing a single app named `contact`
* All templates are organized under `templates/` following Django's naming convention
* Form, view, and template layers are separated and connected via URLs

Folder layout:

```
contact_project/
├── contact/
│   ├── forms.py              # ContactForm class and validation logic
│   ├── views.py              # Class-based views handling form logic
│   ├── urls.py               # App-level routes
│   ├── templates/
│   │   ├── base.html         # Base layout for all templates
│   │   └── contact/
│   │       ├── contact_form.html   # Contact form template
│   │       └── success.html        # Success page
├── contact_project/
│   ├── settings.py
│   ├── urls.py               # Project-level routes
├── manage.py
```

---

## Development Flow

### 1. Form (forms.py)

The `ContactForm` class defines three fields: name, email, and message. Django’s built-in field types are used to ensure basic validation. Additional custom validation logic is included in the form using Django's `clean_<fieldname>()` method pattern. For example, `clean_name()` ensures the name contains no numeric characters.

Pattern used:

* Form class inherits from `forms.Form`
* Field types are declared as class attributes
* Custom validation is defined per field

This layer is responsible for:

* Validating form input
* Preparing clean data for the view

---

### 2. View (views.py)

Form handling is done using Django’s `FormView`, a class-based view that simplifies GET and POST logic. The form is rendered on GET and processed on POST. Upon successful validation, the view redirects to a success page.

Pattern used:

* The form view class inherits from `FormView`
* Attributes like `form_class`, `template_name`, and `success_url` are configured
* The `form_valid()` method is overridden for post-validation logic

This layer is responsible for:

* Displaying the form page
* Processing user input
* Redirecting after submission

---

### 3. URL Routing (urls.py)

Two URL paths are defined: one for displaying the contact form, and another for showing a success message after the form is submitted. App-level URLs are included in the project’s main routing configuration.

Pattern used:

* Use of `path()` with `.as_view()` for class-based views
* Namespaces for clean referencing in templates

This layer is responsible for:

* Linking views to accessible endpoints
* Managing page navigation flow

---

### 4. Templates (contact\_form.html, success.html)

Templates use Django's template inheritance system. The `base.html` file defines common structure like `<head>`, `<body>`, and navigation. Each individual template overrides only what it needs using `{% block %}` tags.

Pattern used:

* Child templates extend a base layout
* `{% block %}` is used to insert custom content into sections like `<title>` and `<main>`
* Template variables and CSRF token are used for secure form rendering

This layer is responsible for:

* Rendering HTML pages for form and success views
* Providing user interface structure

---

## Form Handling Pattern Summary

1. Define the form fields and validation in `forms.py`
2. Use class-based views in `views.py` to render and process the form
3. Configure URLs to point to the views
4. Create templates that render the form using Django’s template language
5. Validate and redirect users as needed

---

## Purpose and Use Cases

This project is ideal for:

* Learning how Django handles forms
* Understanding class-based views
* Practicing template inheritance
* Building contact or feedback forms
* Building admin panels or custom input forms

