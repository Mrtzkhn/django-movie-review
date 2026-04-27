# 🎬 Django Movie Review App

A full-featured movie review platform built with Django. Includes user authentication, media listings, and Tailwind CSS for a clean UI.

---

## 🚀 Features

* ✅ **User Authentication** – Register, log in, and manage your account.
* ✅ **CRUD Operations** – Add, edit, delete, and view movie records.
* ✅ **Admin Panel** – Full admin interface for managing models.
* ✅ **Responsive UI** – Styled with **Tailwind CSS**.
* ✅ **Fixture Data** – Easily load demo media, genres, and reviews.

---

## ⚙️ Installation Guide

To run this project locally:

### 📦 1. Clone the Repository

```bash
git clone https://github.com/Mrtzkhn/django-movieReview.git
cd django-movieReview
```

### 🧪 2. Set Up Virtual Environment

```bash
python -m venv env
# For Unix/macOS:
source env/bin/activate  # On Windows: env\Scripts\activate
```

### 📥 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 🎨 Tailwind CSS Setup

Tailwind is used for styling. Follow these steps to configure it.

### 🛠️ 4. Install Node.js Dependencies

Make sure [Node.js](https://nodejs.org/) and [npm](https://www.npmjs.com/) are installed.

```bash
npm install
```

> This uses the `package.json` in the root of the project. It should include `tailwindcss`, `postcss`, and `autoprefixer`.

### 🧱 5. Compile Tailwind CSS

```bash
npx tailwindcss -i ./static/css/src/input.css -o ./static/css/output.css --watch
```

> You can modify `tailwind.config.js` to customize Tailwind behavior.

---

## 🔄 6. Apply Migrations

```bash
python manage.py migrate
```

## 📚 7. Load Sample Fixture Data

```bash
python manage.py shell < account/fixtures/create_user.py
python manage.py loaddata core/fixtures/persons.json
python manage.py loaddata core/fixtures/genres.json
python manage.py loaddata core/fixtures/reviews.json
python manage.py loaddata core/fixtures/media.json
```

## 🚀 8. Start the Development Server

```bash
python manage.py runserver
```

Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 🔐 Admin Panel

You can access the Django admin panel at:

👉 [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

Here is the Admin credentials:

```
username: admin_user
password: 1234
```

---

## 📁 Project Structure

<details>
<summary>Click to view full structure</summary>

```
django-movieReview/
├── account/
│   ├── admin.py
│   ├── fixtures/
│   │   └── create_user.py
│   ├── form.py
│   ├── migrations/
│   ├── models.py
│   ├── static/
│   ├── templates/
│   ├── urls.py
│   └── views.py
├── config/          ← Django project settings
├── core/
│   ├── admin.py
│   ├── fixtures/
│   ├── form.py
│   ├── migrations/
│   ├── models.py
│   ├── static/
│   ├── templates/
│   ├── urls.py
│   └── views.py
├── manage.py
├── package.json     ← Tailwind & PostCSS packages
├── requirements.txt
├── static/
│   ├── css/
│   │   └── src/input.css
│   ├── js/
│   └── pics/
├── tailwind.config.js
└── templates/
    ├── base.html
    └── message.html
```

</details>

---

## 📝 License

This project is licensed under the **GNU General Public License v3.0**.
See the [LICENSE](LICENSE) file for details.