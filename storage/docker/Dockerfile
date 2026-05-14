FROM python:3.12-slim

ARG USER_ID=1000
ARG GROUP_ID=1000
ENV USER_ID=$USER_ID
ENV GROUP_ID=$GROUP_ID
ENV USER='develop'
ENV GROUP='develop'
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1
ENV POETRY_VERSION=1.8.3
ENV POETRY_VIRTUALENVS_IN_PROJECT=false
ENV POETRY_VIRTUALENVS_CREATE=true

RUN addgroup --gid ${GROUP_ID} --quiet ${GROUP} \
  && adduser --uid ${GROUP_ID} --ingroup ${USER} --disabled-password --gecos "" ${USER} \
  && adduser ${USER} root

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        curl \
        git \
        ca-certificates \
        gnupg \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip setuptools wheel typing_extensions \
    && pip install "poetry==$POETRY_VERSION" \
    && apt-get update \
    && apt-get install -y --no-install-recommends python3-venv python3-pip \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://deb.nodesource.com/setup_22.x | bash - \
     && apt-get install -y nodejs \
     && apt-get update\
     && apt-get install -y npm \
     && apt-get clean \
     && rm -rf /var/lib/apt/lists/*

ARG WORK_DIR='/app'

RUN mkdir -p $WORK_DIR/storage/docker/cache \
    && chown -R $USER:$GROUP "${WORK_DIR}"

USER $USER

RUN echo "alias app='./_app' \n""alias ls='ls \$LS_OPTIONS' \n""alias ll='ls \$LS_OPTIONS -l' \n""alias l='ls \$LS_OPTIONS -lA' \n" >> ~/.bashrc

WORKDIR $WORK_DIR
ENV POETRY_VIRTUALENVS_IN_PROJECT=true

COPY .venv poetry.lock pyproject.toml "${WORK_DIR}"/

RUN poetry install --no-root

CMD ["poetry", "run", "python", "-m", "bot"]


