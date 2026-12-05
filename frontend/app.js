const API = "http://127.0.0.1:8000"

const loginForm = document.getElementById("loginForm")
const loginError = document.getElementById("loginError")
const loginSection = document.getElementById("loginSection")
const appSection = document.getElementById("appSection")
const transactionForm = document.getElementById("transactionForm")
const transactionList = document.getElementById("transactionList")
const transactionError = document.getElementById("transactionError")
const logoutBtn = document.getElementById("logoutBtn")

function mostrarApp() {
  loginSection.style.display = "none"
  appSection.style.display = "block"
}

function mostrarLogin() {
  loginSection.style.display = "block"
  appSection.style.display = "none"
}

async function refreshToken() {
  const refresh = localStorage.getItem("refresh_token")
  const res = await fetch(API + "/auth/refresh", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh_token: refresh })
  })
  if (!res.ok) {
    throw new Error("refresh vencido")
  }
  const data = await res.json()
  localStorage.setItem("access_token", data.access_token)
  localStorage.setItem("refresh_token", data.refresh_token)
  return data.access_token
}

async function fetchComAuth(url, options = {}) {
  let access = localStorage.getItem("access_token")
  let res = await fetch(url, {
    ...options,
    headers: { ...options.headers, "Authorization": "Bearer " + access }
  })
  if (res.status === 401) {
    access = await refreshToken()
    res = await fetch(url, {
      ...options,
      headers: { ...options.headers, "Authorization": "Bearer " + access }
    })
  }
  return res
}

async function carregarTransacoes() {
  const res = await fetchComAuth(API + "/transactions/")
  if (!res.ok) {
    transactionError.textContent = "Nao foi possivel carregar. Faca login de novo."
    return
  }
  const data = await res.json()
  transactionList.innerHTML = ""
  data.forEach((t) => {
    const li = document.createElement("li")
    li.textContent = t.type + " - R$ " + t.amount + " - " + t.description
    transactionList.appendChild(li)
  })
}

loginForm.addEventListener("submit", async (e) => {
  e.preventDefault()
  loginError.textContent = ""
  const email = document.getElementById("email").value
  const password = document.getElementById("password").value
  const form = new URLSearchParams()
  form.append("username", email)
  form.append("password", password)
  const res = await fetch(API + "/auth/login", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: form
  })
  if (!res.ok) {
    loginError.textContent = "Email ou senha invalidos"
    return
  }
  const data = await res.json()
  localStorage.setItem("access_token", data.access_token)
  localStorage.setItem("refresh_token", data.refresh_token)
  mostrarApp()
  carregarTransacoes()
})

transactionForm.addEventListener("submit", async (e) => {
  e.preventDefault()
  transactionError.textContent = ""
  const body = {
    amount: parseFloat(document.getElementById("amount").value),
    type: document.getElementById("type").value,
    description: document.getElementById("description").value,
    category_id: parseInt(document.getElementById("categoryId").value)
  }
  const res = await fetchComAuth(API + "/transactions/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body)
  })
  if (!res.ok) {
    transactionError.textContent = "Nao foi possivel criar. Verifique a categoria."
    return
  }
  document.getElementById("description").value = ""
  carregarTransacoes()
})

logoutBtn.addEventListener("click", () => {
  localStorage.removeItem("access_token")
  localStorage.removeItem("refresh_token")
  mostrarLogin()
})

if (localStorage.getItem("access_token")) {
  mostrarApp()
  carregarTransacoes()
}