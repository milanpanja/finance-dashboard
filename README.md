# 💰 Finance Dashboard System

A **Django-based finance dashboard** where different users (Admin, Analyst, Viewer) can manage and view financial records with role-based access control.

---

## 📝 Features

* User Management (Create, Edit, Delete users)
* Role-based access:
* **Admin:** full access
* **Analyst:** view & analyze records
* **Viewer:** view-only access
* Financial Records Management
* Responsive Dashboard using Tailwind CSS
* REST API endpoints for front-end integration

---

## 🛠 Prerequisites

Make sure you have installed the following on your machine:

* Python 3.11+
* Node.js & npm (optional, if you want to use frontend tooling)
* pip (Python package manager)
* virtualenv (recommended)

---

## 📦 Installation

### 1️⃣ Clone the repository

git clone https://github.com/milanpanja/finance-dashboard.git 

cd finance-dashboard

### 2️⃣ Create a virtual environment

<pre class="overflow-visible! px-0!" data-start="1226" data-end="1341"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python3 -m venv venv
</span><span>source</span><span> venv/bin/activate   </span><span># Linux / Mac</span><span>
</span><span># OR</span><span>
venv\Scripts\activate      </span><span># Windows</span><span>
</span></span></code></div></div></pre>

### 3️⃣ Install Python dependencies

<pre class="overflow-visible! px-0!" data-start="1380" data-end="1423"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install -r requirements.txt
</span></span></code></div></div></pre>

> `requirements.txt` should include:
>
> <pre class="overflow-visible! px-0!" data-start="1464" data-end="1531"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Django==6.0
> djangorestframework
> django-cors-headers
> </span></span></code></div></div></pre>

### 4️⃣ Setup Database

<pre class="overflow-visible! px-0!" data-start="1557" data-end="1625"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python manage.py makemigrations
python manage.py migrate
</span></span></code></div></div></pre>

### 5️⃣ Create superuser

<pre class="overflow-visible! px-0!" data-start="1653" data-end="1697"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python manage.py createsuperuser
</span></span></code></div></div></pre>

This allows you to log in as  **Admin** .

---

## ⚡ Running the Project

### 1️⃣ Start Django Server

<pre class="overflow-visible! px-0!" data-start="1800" data-end="1838"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python manage.py runserver
</span></span></code></div></div></pre>

The backend will be available at:

<pre class="overflow-visible! px-0!" data-start="1876" data-end="1906"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>http:</span><span>//127.0.0.1:8000/</span><span>
</span></span></code></div></div></pre>

### 2️⃣ Access Admin Dashboard

<pre class="overflow-visible! px-0!" data-start="1940" data-end="1976"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>http:</span><span>//127.0.0.1:8000/admin/</span><span>
</span></span></code></div></div></pre>

Use the superuser credentials you created.

---

## 🌐 API Endpoints

| Endpoint               | Method | Description                |
| ---------------------- | ------ | -------------------------- |
| `/api/users/`        | GET    | List all users             |
| `/api/users/<id>/`   | GET    | Get single user            |
| `/api/users/<id>/`   | PUT    | Update user data           |
| `/api/records/`      | GET    | List financial records     |
| `/api/records/<id>/` | PUT    | Update record              |
| `/api/register/`     | POST   | Register new user          |
| `/api/login/`        | POST   | Login user (returns token) |

---

## 🎨 Frontend Pages

* `index.html` – Dashboard Home
* `users.html` – Users List
* `edit.html` – Edit User Page
* `records.html` – Financial Records

> All pages are **responsive** with Tailwind CSS.

---

## 🔧 Additional Notes

* Use **Bearer token** for API requests.
* Recommended workflow:

1. Admin creates users → assigns roles
2. Users log in → view dashboard / update records according to role

* Tailwind is included via CDN, no extra frontend build step required.

---

## 🖥 Start Development (Optional)

<pre class="overflow-visible! px-0!" data-start="2990" data-end="3098"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span># Activate virtual environment</span><span>
</span><span>source</span><span> venv/bin/activate

</span><span># Run server</span><span>
python manage.py runserver
</span></span></code></div></div></pre>

> Edit Python/Django code → refresh browser → see changes live.

---

## 📂 Project Structure

<pre class="overflow-visible! px-0!" data-start="3195" data-end="3517"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>finance_dashboard/
├── config/             </span><span># Django project settings</span><span>
├── </span><span>users</span><span>/              </span><span># User app (models, views, serializers)</span><span>
├── records/            </span><span># Financial records app</span><span>
├── templates/          </span><span># HTML templates</span><span>
├── static/             </span><span># CSS / JS / images</span><span>
├── manage.py
├── requirements.txt
└── README.md
</span></span></code></div></div></pre>
