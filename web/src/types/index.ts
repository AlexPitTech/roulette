export interface Item {
  id: number
  name: string
  img: string | null
}

export interface Category {
  id: number
  name: string
  items: Item[]
}

export interface CategoriesResponse {
  data: {
    categories: Category[]
  }
  status: string
  error: string | null
}