
FROM dhi.io/php:8.6-fpm AS runtime-base

FROM dhi.io/php:8.6-dev AS builder

USER root

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libpq-dev \
        pax-utils \
    && rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    cd /opt/php-8.6/src/ext/pdo_pgsql; \
    phpize; \
    ./configure \
        --with-php-config="$(command -v php-config)" \
        --with-pdo-pgsql; \
    make -j"$(nproc)"; \
    make install

RUN php \
    -d "extension=$(php-config --extension-dir)/pdo_pgsql.so" \
    --ri pdo_pgsql

COPY --from=runtime-base / /runtime-root

RUN set -eux; \
    extension="$(php-config --extension-dir)/pdo_pgsql.so"; \
    mkdir -p /tmp/runtime-libs; \
    lddtree -l "${extension}" | while IFS= read -r library; do \
        case "${library}" in \
            /*) \
                if [ ! -e "/runtime-root${library}" ]; then \
                    cp -a --parents "${library}" /tmp/runtime-libs/; \
                fi \
                ;; \
        esac; \
    done

FROM runtime-base AS runtime

COPY --from=builder \
    /opt/php-8.6/lib/php/extensions \
    /opt/php-8.6/lib/php/extensions

COPY --from=builder /tmp/runtime-libs/ /

COPY 20-pdo_pgsql.ini \
    /usr/local/etc/php/conf.d/20-pdo_pgsql.ini

