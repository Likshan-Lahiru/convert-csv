#!/usr/bin/env python3
"""
csv_to_mysql_hardcoded_v2.py (resilient)
----------------------------------------
- Hardcoded CONFIG for PyCharm
- Infers schema from CSV
- Ensures a minimum VARCHAR width (VARCHAR_MIN)
- Optionally scans the entire CSV (by setting SAMPLE_ROWS very large)
- Auto-widens offending VARCHAR columns on MySQL 1406 'Data too long' during insert

Requires:
  pip install mysql-connector-python
"""

import csv
import os
import re
import sys
import unicodedata
from decimal import Decimal, InvalidOperation
from datetime import datetime
from types import SimpleNamespace

try:
    import mysql.connector as mysql
    from mysql.connector.errors import DataError
except Exception as e:
    print("[ERROR] mysql-connector-python is required. Install with: pip install mysql-connector-python", file=sys.stderr)
    raise

# ============================
# CONFIG — EDIT THESE VALUES
# ============================
CONFIG = SimpleNamespace(
    CSV_PATH=os.path.abspath(os.path.join(os.path.dirname(__file__), 'gvSales.csv')),  # or absolute path
    TABLE='gvsales',
    ADD_ID=True,                  # add id INT AUTO_INCREMENT PK
    IF_EXISTS='replace',          # 'fail' | 'replace' | 'append'
    DELIMITER=',',
    ENCODING='utf-8',
    SAMPLE_ROWS=10**9,            # effectively "scan whole file" for inference
    TREAT_EMPTY_AS_NULL=True,
    VARCHAR_MIN=255,              # enforce minimum VARCHAR width at table creation
    AUTO_WIDEN_ON_1406=True,      # ALTER TABLE on-the-fly if a value exceeds current VARCHAR length
    WIDEN_CAP=1000,               # maximum width to widen to automatically
    MYSQL_HOST='localhost',
    MYSQL_PORT=3306,
    MYSQL_DB='testdb',
    MYSQL_USER='root',
    MYSQL_PASSWORD='Lahiru@1234'
)

MYSQL_RESERVED = {
    'add','all','alter','analyze','and','as','asc','between','bigint','binary','blob','both','by','call','cascade',
    'case','change','char','check','collate','column','condition','constraint','continue','convert','create','cross',
    'current_date','current_time','current_timestamp','database','databases','day_hour','day_microsecond','day_minute',
    'day_second','dec','decimal','declare','default','delayed','delete','desc','describe','deterministic','distinct',
    'distinctrow','div','double','drop','dual','each','else','elseif','enclosed','escaped','exists','exit','explain',
    'false','fetch','float','for','force','foreign','from','fulltext','generated','grant','group','having','high_priority',
    'if','ignore','in','index','infile','inner','inout','insensitive','insert','int','integer','interval','into','is',
    'iterate','join','key','keys','kill','leading','leave','left','like','limit','linear','lines','load','localtime',
    'localtimestamp','lock','long','loop','low_priority','match','mediumint','minute_microsecond','minute_second','mod',
    'natural','not','no_write_to_binlog','null','numeric','on','optimize','or','order','outer','outfile','partial','partition',
    'precision','primary','procedure','purge','range','read','reads','read_write','real','references','regexp','release',
    'rename','repeat','replace','require','restrict','return','revoke','right','rlike','schema','schemas','second_microsecond',
    'select','sensitive','separator','set','show','smallint','spatial','specific','sql','sqlexception','sqlstate','sqlwarning',
    'sql_big_result','sql_calc_found_rows','sql_small_result','ssl','starting','straight_join','table','terminated','then',
    'tinyint','to','trailing','trigger','true','undo','union','unique','unlock','unsigned','update','usage','use','using',
    'utc_date','utc_time','utc_timestamp','values','varbinary','varchar','varcharacter','varying','when','where','while','with','write','xor','year_month','zerofill'
}

def slugify_identifier(name: str) -> str:
    normalized = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode('ascii')
    s = re.sub(r"[^0-9A-Za-z_]+", "_", normalized).strip('_')
    if not s:
        s = "col"
    if s[0].isdigit():
        s = f"c_{s}"
    if s.lower() in MYSQL_RESERVED:
        s = f"{s}_col"
    return s[:64]

def detect_type(values, prefer_decimal=True):
    has_null = False
    is_int = True
    is_float = True
    is_date = True
    is_datetime = True
    max_int_digits = 0
    max_prec = 0
    max_scale = 0
    max_len = 0
    has_frac_seconds = False

    def try_parse_date(s):
        fmts = ["%Y-%m-%d","%d-%m-%Y","%m/%d/%Y","%Y/%m/%d","%d/%m/%Y"]
        for f in fmts:
            try:
                datetime.strptime(s, f)
                return True
            except ValueError:
                continue
        return False

    def try_parse_datetime(s):
        fmts = ["%Y-%m-%d %H:%M:%S","%Y-%m-%d %H:%M:%S.%f","%d-%m-%Y %H:%M:%S","%m/%d/%Y %H:%M:%S","%Y/%m/%d %H:%M:%S"]
        for f in fmts:
            try:
                dt = datetime.strptime(s, f)
                return True, (dt.microsecond > 0)
            except ValueError:
                continue
        try:
            if 'T' in s:
                s2 = s.replace('Z','').replace('T',' ')
                dt = datetime.fromisoformat(s2)
                return True, (dt.microsecond > 0)
        except Exception:
            pass
        return False, False

    for v in values:
        if v is None:
            has_null = True
            continue
        s = str(v).strip()
        if s == "":
            has_null = True
            continue
        max_len = max(max_len, len(s))
        if is_int:
            if re.fullmatch(r"[-+]?\d+", s):
                max_int_digits = max(max_int_digits, len(s.lstrip('+-')))
            else:
                is_int = False
        if is_float and not is_int:
            try:
                d = Decimal(s)  # noqa: F841
                t = s.lstrip('+-')
                if '.' in t:
                    i, f = t.split('.', 1)
                    prec = len(i.replace('_','')) + len(f.replace('_',''))
                    scale = len(f.replace('_',''))
                    if re.search(r"[eE]", s):
                        prec = max(prec, 6)
                        scale = max(scale, 6)
                else:
                    prec = len(t.replace('_',''))
                    scale = 0
                max_prec = max(max_prec, prec)
                max_scale = max(max_scale, scale)
            except InvalidOperation:
                is_float = False
        if is_date:
            if not try_parse_date(s):
                is_date = False
        if is_datetime:
            ok, has_frac = try_parse_datetime(s)
            if not ok:
                is_datetime = False
            has_frac_seconds = has_frac_seconds or has_frac

    if is_int:
        return ("BIGINT" if max_int_digits > 9 else "INT"), has_null
    if is_float:
        if prefer_decimal:
            precision = min(max(max_prec, 10), 38)
            scale = min(max(max_scale, 0), 12)
            if scale >= precision:
                precision = scale + 4
            return (f"DECIMAL({precision},{scale})"), has_null
        else:
            return ("DOUBLE"), has_null
    if is_datetime:
        return ("DATETIME(6)" if has_frac_seconds else "DATETIME"), has_null
    if is_date:
        return ("DATE"), has_null
    if max_len <= 255:
        return (f"VARCHAR({max(max_len, 1)})"), has_null
    elif max_len <= 1000:
        return ("VARCHAR(1000)"), has_null
    else:
        return ("TEXT"), has_null

def infer_schema(csv_path, delimiter=',', encoding='utf-8', sample_rows=5000, treat_empty_as_null=True):
    with open(csv_path, 'r', encoding=encoding, newline='') as f:
        reader = csv.reader(f, delimiter=delimiter)
        raw_headers = next(reader)
        seen = set()
        headers = []
        for h in raw_headers:
            s = slugify_identifier(h)
            base = s
            i = 1
            while s.lower() in seen:
                s = f"{base}_{i}"
                i += 1
            headers.append(s)
            seen.add(s.lower())
        columns = [[] for _ in headers]
        row_count = 0
        for row in reader:
            if len(row) == 0:
                continue
            if len(row) < len(headers):
                row = row + [''] * (len(headers) - len(row))
            elif len(row) > len(headers):
                row = row[:len(headers)]
            for i, v in enumerate(row):
                if treat_empty_as_null and (v is None or str(v).strip() == ""):
                    columns[i].append(None)
                else:
                    columns[i].append(v)
            row_count += 1
            if row_count >= sample_rows:
                break
        schema = []
        for i, col in enumerate(columns):
            coltype, has_null = detect_type(col)
            # Enforce minimum VARCHAR width
            if coltype.startswith("VARCHAR("):
                m = re.search(r"VARCHAR\((\d+)\)", coltype, re.IGNORECASE)
                if m:
                    size = int(m.group(1))
                    if size < CONFIG.VARCHAR_MIN:
                        coltype = f"VARCHAR({CONFIG.VARCHAR_MIN})"
            schema.append((headers[i], coltype, has_null))
        return raw_headers, headers, schema

def build_create_table_sql(table, schema, add_id=False):
    parts = []
    if add_id:
        parts.append("`id` INT NOT NULL AUTO_INCREMENT PRIMARY KEY")
    for name, coltype, has_null in schema:
        null_sql = "NULL" if has_null else "NOT NULL"
        parts.append(f"`{name}` {coltype} {null_sql}")
    cols_sql = ",\n  ".join(parts)
    return f"CREATE TABLE `{table}` (\n  {cols_sql}\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;"

def connect_mysql():
    return mysql.connect(
        host=CONFIG.MYSQL_HOST,
        port=CONFIG.MYSQL_PORT,
        user=CONFIG.MYSQL_USER,
        password=CONFIG.MYSQL_PASSWORD,
        database=CONFIG.MYSQL_DB,
        autocommit=False,
        charset='utf8mb4',
        collation='utf8mb4_unicode_ci',
    )

def table_exists(conn, table):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema=%s AND table_name=%s", (conn.database, table))
    exists = cur.fetchone()[0] > 0
    cur.close()
    return exists

def create_or_replace_table(conn, table, create_sql):
    cur = conn.cursor()
    try:
        if table_exists(conn, table):
            if CONFIG.IF_EXISTS == 'fail':
                raise RuntimeError(f"Table `{table}` already exists (set IF_EXISTS to 'append' or 'replace')")
            elif CONFIG.IF_EXISTS == 'replace':
                cur.execute(f"DROP TABLE `{table}`")
                conn.commit()
                cur.execute(create_sql)
                conn.commit()
            elif CONFIG.IF_EXISTS == 'append':
                pass
            else:
                raise RuntimeError("Invalid IF_EXISTS option")
        else:
            cur.execute(create_sql)
            conn.commit()
    finally:
        cur.close()

def current_varchar_size(conn, table, colname):
    cur = conn.cursor()
    cur.execute(
        """
        SELECT DATA_TYPE, CHARACTER_MAXIMUM_LENGTH
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s AND COLUMN_NAME=%s
        """,
        (conn.database, table, colname),
    )
    row = cur.fetchone()
    cur.close()
    if not row:
        return None, None
    return row[0], row[1]

def widen_varchar(conn, table, colname, new_size):
    dtype, cur_len = current_varchar_size(conn, table, colname)
    if dtype is None:
        return
    if dtype.upper() != 'VARCHAR':
        # Don't auto-change non-VARCHAR types
        return
    if cur_len is not None and cur_len >= new_size:
        return
    target = min(max(new_size, CONFIG.VARCHAR_MIN), CONFIG.WIDEN_CAP)
    cur = conn.cursor()
    print(f"[INFO] ALTER TABLE `{table}` MODIFY `{colname}` VARCHAR({target}) NULL;")
    cur.execute(f"ALTER TABLE `{table}` MODIFY `{colname}` VARCHAR({target}) NULL")
    conn.commit()
    cur.close()

def insert_rows(conn, table, csv_path, headers_sanitized, batch_size=1000):
    placeholders = ','.join(['%s'] * len(headers_sanitized))
    cols_sql = ','.join([f"`{h}`" for h in headers_sanitized])
    sql = f"INSERT INTO `{table}` ({cols_sql}) VALUES ({placeholders})"
    cur = conn.cursor()
    batch = []
    total = 0
    with open(csv_path, 'r', encoding=CONFIG.ENCODING, newline='') as f:
        reader = csv.reader(f, delimiter=CONFIG.DELIMITER)
        next(reader, None)
        for row in reader:
            if len(row) == 0:
                continue
            if len(row) < len(headers_sanitized):
                row = row + [''] * (len(headers_sanitized) - len(row))
            elif len(row) > len(headers_sanitized):
                row = row[:len(headers_sanitized)]
            if CONFIG.TREAT_EMPTY_AS_NULL:
                row = [None if (v is None or str(v).strip()=="") else v for v in row]
            batch.append(row)
            if len(batch) >= batch_size:
                try:
                    cur.executemany(sql, batch)
                    total += len(batch)
                    batch = []
                except DataError as e:
                    if CONFIG.AUTO_WIDEN_ON_1406 and "Data too long for column" in str(e):
                        for r in batch:
                            try:
                                cur.execute(sql, r)
                                total += 1
                            except DataError as e2:
                                m = re.search(r"for column '([^']+)'", str(e2))
                                if m:
                                    col = m.group(1)
                                    idx = headers_sanitized.index(col)
                                    val = r[idx]
                                    needed = len(str(val)) if val is not None else CONFIG.VARCHAR_MIN
                                    widen_varchar(conn, table, col, needed)
                                    cur.execute(sql, r)  # retry once
                                    total += 1
                                else:
                                    raise
                        batch = []
                    else:
                        raise
        if batch:
            try:
                cur.executemany(sql, batch)
                total += len(batch)
            except DataError as e:
                if CONFIG.AUTO_WIDEN_ON_1406 and "Data too long for column" in str(e):
                    for r in batch:
                        try:
                            cur.execute(sql, r)
                            total += 1
                        except DataError as e2:
                            m = re.search(r"for column '([^']+)'", str(e2))
                            if m:
                                col = m.group(1)
                                idx = headers_sanitized.index(col)
                                val = r[idx]
                                needed = len(str(val)) if val is not None else CONFIG.VARCHAR_MIN
                                widen_varchar(conn, table, col, needed)
                                cur.execute(sql, r)
                                total += 1
                            else:
                                raise
                else:
                    raise
    conn.commit()
    cur.close()
    return total

def main():
    csv_path = CONFIG.CSV_PATH
    if not os.path.exists(csv_path):
        print(f"[ERROR] CSV file not found: {csv_path}", file=sys.stderr)
        sys.exit(1)

    table = slugify_identifier(CONFIG.TABLE)

    print(f"[INFO] Inferring schema from: {csv_path}")
    raw_headers, headers_sanitized, schema = infer_schema(
        csv_path,
        delimiter=CONFIG.DELIMITER,
        encoding=CONFIG.ENCODING,
        sample_rows=CONFIG.SAMPLE_ROWS,
        treat_empty_as_null=CONFIG.TREAT_EMPTY_AS_NULL
    )

    print("[INFO] CSV headers → table columns:")
    for raw, san in zip(raw_headers, headers_sanitized):
        same = "" if raw == san else f"  (→ `{san}`)"
        print(f"  - {raw}{same}")

    create_sql = build_create_table_sql(table, schema, add_id=CONFIG.ADD_ID)
    print("\n[INFO] Proposed CREATE TABLE:\n")
    print(create_sql)
    print("\n[INFO] Connecting to MySQL and preparing table…")

    conn = connect_mysql()
    try:
        create_or_replace_table(conn, table, create_sql)
        print(f"[INFO] Inserting rows into `{table}`…")
        total = insert_rows(conn, table, csv_path, headers_sanitized)
        print(f"[SUCCESS] Inserted {total} rows into `{table}`.")
    finally:
        try:
            conn.close()
        except Exception:
            pass

if __name__ == '__main__':
    main()
