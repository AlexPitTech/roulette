import type { CategoriesResponse } from '../types'
import { baseUrl } from "./common.ts";


export async function fetchCategories(): Promise<CategoriesResponse> {
  const res = await fetch(`${baseUrl}/categories`)

  if (!res.ok) {
    throw new Error('Ошибка загрузки категорий')
  }

  return res.json()
}