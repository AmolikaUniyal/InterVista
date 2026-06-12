import { useQuery } from '@tanstack/react-query'
import { useMemo, useState } from 'react'
import { Button } from '../../../../components/ui/Button'
import { Card } from '../../../../components/ui/Card'
import { DataTable } from '../../../../components/ui/Table'
import { Input } from '../../../../components/ui/Input'
import { Badge } from '../../../../components/ui/Badge'
import { amieApi } from '../../api/amieApi'
import { users as fallbackUsers } from '../../api/mockData'

export default function AdminUsersPage() {
  const [query, setQuery] = useState('')
  const { data } = useQuery({ queryKey: ['admin-users'], queryFn: amieApi.users, placeholderData: { results: fallbackUsers } })
  const rows = useMemo(() => (data?.results ?? []).filter((user) => `${user.name} ${user.email}`.toLowerCase().includes(query.toLowerCase())), [data, query])
  return <section className="stack"><h1>User Management</h1><Card><div className="toolbar"><Input aria-label="Search users" placeholder="Search users" value={query} onChange={(event) => setQuery(event.target.value)} /></div><DataTable rows={rows} getKey={(row) => row.id} columns={[{ header: 'Name', cell: (row) => row.name }, { header: 'Email', cell: (row) => row.email }, { header: 'Role', cell: (row) => <Badge>{row.role}</Badge> }, { header: 'Actions', cell: () => <div className="actions"><Button variant="secondary">View</Button><Button variant="secondary">Block</Button><Button variant="danger">Delete</Button></div> }]} /></Card></section>
}
