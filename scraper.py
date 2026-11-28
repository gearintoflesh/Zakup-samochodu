def update_offers(existing_list, fetched_list):
    fetched_map = {item["id"]: item for item in fetched_list}
    updated = []
    new_count = 0
    inactive_count = 0

    # 1. Aktualizacja istniejących ofert
    for old_item in existing_list:
        oid = old_item["id"]
        if oid in fetched_map:
            # Oferta nadal aktywna (można też zaktualizować np. cenę)
            fresh = fetched_map[oid]
            old_item["price"] = fresh["price"]
            old_item["image"] = fresh["image"] or old_item.get("image", "")
            if not old_item.get("active", True):
                old_item["active"] = True
                old_item.pop("inactive_since", None)
            updated.append(old_item)
        else:
            # Oferta zniknęła z wyników -> oznaczamy jako nieaktywną
            if old_item.get("active", True):
                old_item["active"] = False
                old_item["inactive_since"] = datetime.now().strftime("%Y-%m-%d")
                inactive_count += 1
            updated.append(old_item)

    # 2. Dodanie zupełnie nowych ofert na początek
    existing_ids = {item["id"] for item in updated}
    new_items = []
    for oid, fresh in fetched_map.items():
        if oid not in existing_ids:
            fresh["active"] = True
            new_items.append(fresh)
            new_count += 1

    return new_items + updated, new_count, inactive_count
