{% load static %}
<header class="zb-nav">
  <div class="zb-nav__inner">
    <a href="{% url 'core:home' %}" class="zb-brand">
      <span class="zb-brand__mark">
        <svg viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M16 2 L28 7 V16 C28 23.5 22.8 27.8 16 30 C9.2 27.8 4 23.5 4 16 V7 Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>
          <path d="M11 16.5 L14.5 20 L21.5 12" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </span>
      <span class="zb-brand__text">ZenBoost<span class="zb-brand__accent">VPN</span></span>
    </a>

    <nav class="zb-nav__links">
      <a href="{% url 'core:home' %}#how">Как это работает</a>
      <a href="{% url 'core:home' %}#plans">Тарифы</a>
      <a href="{% url 'core:home' %}#servers">Серверы</a>
      <a href="{% url 'core:home' %}#faq">Вопросы</a>
    </nav>

    <div class="zb-nav__actions">
      {% if user.is_authenticated %}
        <a href="{% url 'dashboard:index' %}" class="zb-btn zb-btn--ghost">Личный кабинет</a>
        <a href="{% url 'accounts:logout' %}" class="zb-btn zb-btn--text">Выйти</a>
      {% else %}
        <a href="{% url 'accounts:login' %}" class="zb-btn zb-btn--ghost">Войти</a>
        <a href="{% url 'accounts:register' %}" class="zb-btn zb-btn--primary">Подключиться</a>
      {% endif %}
    </div>

    <button class="zb-burger" id="zbBurger" aria-label="Меню">
      <span></span><span></span><span></span>
    </button>
  </div>

  <div class="zb-nav__mobile" id="zbMobileNav">
    <a href="{% url 'core:home' %}#how">Как это работает</a>
    <a href="{% url 'core:home' %}#plans">Тарифы</a>
    <a href="{% url 'core:home' %}#servers">Серверы</a>
    <a href="{% url 'core:home' %}#faq">Вопросы</a>
    <hr>
    {% if user.is_authenticated %}
      <a href="{% url 'dashboard:index' %}">Личный кабинет</a>
      <a href="{% url 'accounts:logout' %}">Выйти</a>
    {% else %}
      <a href="{% url 'accounts:login' %}">Войти</a>
      <a href="{% url 'accounts:register' %}">Подключиться</a>
    {% endif %}
  </div>
</header>
