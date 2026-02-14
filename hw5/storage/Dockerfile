FROM postgres:15

ENV POSTGRES_DB=comments_service
ENV POSTGRES_USER=admin
ENV POSTGRES_PASSWORD=admin

COPY init.sql /docker-entrypoint-initdb.d/

EXPOSE 5432
