export interface Item {
  id: number
  name: string
  img: string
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